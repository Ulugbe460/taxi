import json

from django.http import Http404
from django.shortcuts import render
from django.utils.safestring import mark_safe

from .models import SiteSettings

# Yo'nalish sahifalari: /qarshidan-navoiyga/ va /navoiydan-qarshiga/
ROUTES = {
    "qarshidan-navoiyga": {
        "title": "Qarshidan Navoiyga taksi — har kuni qatnov | Qarshi va Navoiy Taxi.uz",
        "h1": "Qarshidan Navoiyga taksi",
        "description": "Qarshidan Navoiyga taksi har kuni qatnaydi. Yo'lovchi, pochta va yuk tashish. Telegram guruh orqali joy band qiling.",
        "intro": "Qarshi shahridan Navoiy shahriga har kuni taksi qatnaydi. Manzildan manzilgacha xizmat, yo'lovchi, pochta va yuk tashish. Joy band qilish Telegram guruh orqali.",
    },
    "navoiydan-qarshiga": {
        "title": "Navoiydan Qarshiga taksi — har kuni qatnov | Qarshi va Navoiy Taxi.uz",
        "h1": "Navoiydan Qarshiga taksi",
        "description": "Navoiydan Qarshiga taksi har kuni qatnaydi. Yo'lovchi, pochta va yuk tashish. Telegram guruh orqali joy band qiling.",
        "intro": "Navoiy shahridan Qarshi shahriga har kuni taksi qatnaydi. Manzildan manzilgacha xizmat, yo'lovchi, pochta va yuk tashish. Joy band qilish Telegram guruh orqali.",
    },
}


def build_faq(s):
    """Savol-javoblar. Faqat llms.txt (sun'iy intellekt uchun) ishlatadi, sahifada ko'rinmaydi."""
    tg = f"t.me/{s.telegram_group}" if s.telegram_group else "Telegram guruhimiz"
    call = f" yoki adminga qo'ng'iroq qiling ({s.phone_display})" if s.phone_intl else ""

    faq = [
        ("Qarshi va Navoiy Taxi.uz nima?",
         "Qarshi va Navoiy Taxi.uz — Qarshi va Navoiy shaharlari o'rtasida qatnaydigan taksilar haqida ma'lumot beradigan sayt. Shu yo'nalish uchun Telegram guruh ham bor."),
        ("Qarshidan Navoiyga taksini qanday topsam bo'ladi?",
         f"Telegram guruhimizga o'ting: {tg}. Qarshi–Navoiy yo'nalishidagi taksilar shu guruh orqali band qilinadi."),
        ("Navoiydan Qarshiga taksi qayerdan topsam bo'ladi?",
         f"Navoiydan Qarshiga ham Telegram guruh orqali joy band qilinadi: {tg}. Xizmat ikkala yo'nalishda ishlaydi."),
        ("Joyni qanday band qilaman?",
         f"Telegram guruhga yozing{call}. Admin joyingizni yozib qo'yadi. Keyin haydovchi sizga qo'ng'iroq qilib, qayerdan olishni so'raydi."),
        ("Saytdan to'g'ridan-to'g'ri joy band qilsam bo'ladimi?",
         "Yo'q, sayt faqat ma'lumot beradi. Joy band qilish Telegram guruh orqali" + (" yoki telefon orqali" if s.phone_intl else "") + " amalga oshiriladi."),
        ("Telegram guruhga qanday kiraman?",
         f"{tg} havolasini bosing. Telegram ochiladi va guruhga qo'shilasiz."),
        ("Taksi har kuni qatnaydimi?",
         "Ha, Qarshi–Navoiy yo'nalishida taksi har kuni qatnaydi."),
    ]
    if s.departure_list:
        faq.append(("Taksi qaysi vaqtlarda jo'naydi?",
                    f"Qarshidan Navoiyga ham, Navoiydan Qarshiga ham jo'nash vaqtlari: {s.departure_text}. Jadval har kuni bir xil."))
    faq += [
        ("Manzildan manzilgacha olib borishadimi?",
         "Ha, xizmat manzildan manzilgacha. Haydovchi sizga qo'ng'iroq qilib, qayerdan olishni so'raydi."),
        ("Pochta va yuk tashiladimi?",
         "Ha, yo'lovchilar bilan birga pochta va yuk ham tashiladi. Yuk turi va hajmini oldindan adminga ayting."),
    ]
    if s.cars_list:
        faq.append(("Qanday mashinalarda qatnaydi?",
                    f"Taksilar quyidagi mashinalarda qatnaydi: {s.cars_text}."))
    faq += [
        ("Yo'l haqi qancha?",
         "Aniq narxni Telegram guruhda" + (" yoki adminga qo'ng'iroq qilib" if s.phone_intl else "") + " bilib olasiz."),
        ("Yo'lda qancha vaqt ketadi?",
         "Yo'l vaqti yo'l holatiga va chiqish joyingizga bog'liq. Aniq vaqtni haydovchi yoki admin aytadi."),
    ]
    return [{"q": q, "a": a} for q, a in faq]


def _dump(data):
    # "<" belgisini almashtiramiz, shunda </script> bilan sahifa buzilmaydi
    return mark_safe(json.dumps(data, ensure_ascii=False, indent=2).replace("<", "\\u003c"))


def build_jsonld(s):
    """Google uchun saytning qisqacha tavsifi (sahifada ko'rinmaydi)."""
    taxi = {
        "@context": "https://schema.org",
        "@type": "TaxiService",
        "name": "Qarshi va Navoiy Taxi.uz",
        "alternateName": ["Qarshi Navoiy Taxi", "Qarshi-Navoiy taksi", "Qarshi Navoiy taxi.uz"],
        "description": "Qarshi va Navoiy shaharlari o'rtasida har kuni qatnaydigan shaharlararo taksi: yo'lovchi, pochta va yuk tashish.",
        "url": f"{s.site_url}/",
        "areaServed": [
            {"@type": "City", "name": "Qarshi"},
            {"@type": "City", "name": "Navoiy"},
        ],
        "availableLanguage": "uz",
    }
    if s.phone_e164:
        taxi["telephone"] = s.phone_e164
    if s.telegram_url:
        taxi["sameAs"] = [s.telegram_url]
    return [_dump(taxi)]


def _context(page=None):
    s = SiteSettings.load()
    return {"s": s, "faq": build_faq(s), "jsonld": build_jsonld(s), "page": page}


def home(request):
    return render(request, "taxi/index.html", _context())


def route(request, slug):
    page = ROUTES.get(slug)
    if page is None:
        raise Http404
    return render(request, "taxi/index.html", _context(page))


def text_page(template_name, content_type):
    """robots.txt, sitemap.xml, llms.txt uchun umumiy view."""

    def view(request):
        return render(request, template_name, _context(), content_type=content_type)

    return view