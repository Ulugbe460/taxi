import re

from django.db import models

# Telegram guruh havolasi bo'sh qolsa, shu ishlatiladi
DEFAULT_TELEGRAM_GROUP = "Qarshi_Navoiy_taksi1"


class SiteSettings(models.Model):
    """Sayt sozlamalari. Faqat bitta yozuv bo'ladi, admin paneldan tahrirlanadi."""

    site_url = models.URLField(
        "Sayt manzili",
        default="https://qarshinavoiytaxi.uz",
        help_text="Oxirida / belgisi bo'lmasin",
    )
    telegram_group = models.CharField(
        "Telegram guruh",
        max_length=100,
        blank=True,
        default=DEFAULT_TELEGRAM_GROUP,
        help_text="Masalan: Qarshi_Navoiy_taksi1 (to'liq havola yozsangiz ham bo'ladi)",
    )
    phone = models.CharField(
        "Telefon raqam (ixtiyoriy)",
        max_length=20,
        blank=True,
        help_text="Masalan: +998 90 123 45 67. Bo'sh qoldirsangiz, saytda chiqmaydi",
    )
    departure_times = models.CharField(
        "Jo'nash vaqtlari",
        max_length=100,
        blank=True,
        default="09:00, 14:00, 18:00",
        help_text="Vergul bilan yozing: 09:00, 14:00, 18:00",
    )
    cars = models.CharField(
        "Mashina turlari",
        max_length=200,
        blank=True,
        default="Tracker, Onix, Gentra, Cobalt, Ravon",
        help_text="Vergul bilan yozing",
    )

    class Meta:
        verbose_name = "Sayt sozlamalari"
        verbose_name_plural = "Sayt sozlamalari"

    def __str__(self):
        return "Sayt sozlamalari"

    def save(self, *args, **kwargs):
        self.pk = 1
        self.site_url = self.site_url.strip().rstrip("/")
        group = self.telegram_group.strip()
        for prefix in ("https://t.me/", "http://t.me/", "t.me/"):
            if group.startswith(prefix):
                group = group[len(prefix):]
        group = group.lstrip("@").split("?")[0].split("/")[0]
        self.telegram_group = group
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        if not obj.telegram_group:
            obj.telegram_group = DEFAULT_TELEGRAM_GROUP
            obj.save()
        return obj

    @property
    def telegram_url(self):
        return f"https://t.me/{self.telegram_group}" if self.telegram_group else ""

    @property
    def departure_list(self):
        """['09:00', '14:00', '18:00'] — noto'g'ri yozilganlari tashlab yuboriladi."""
        times = []
        for part in self.departure_times.split(","):
            part = part.strip()
            m = re.fullmatch(r"(\d{1,2}):(\d{2})", part)
            if m and int(m.group(1)) < 24 and int(m.group(2)) < 60:
                times.append(f"{int(m.group(1)):02d}:{m.group(2)}")
        return times

    @property
    def departure_text(self):
        return ", ".join(self.departure_list)

    @property
    def cars_list(self):
        return [c.strip() for c in self.cars.split(",") if c.strip()]

    @property
    def cars_text(self):
        return ", ".join(self.cars_list)

    @property
    def phone_intl(self):
        """Faqat raqamlar: 998901234567"""
        digits = re.sub(r"\D", "", self.phone)
        if len(digits) == 9:
            digits = "998" + digits
        return digits

    @property
    def phone_e164(self):
        return f"+{self.phone_intl}" if self.phone_intl else ""

    @property
    def phone_display(self):
        d = self.phone_intl
        if len(d) == 12 and d.startswith("998"):
            return f"+998 {d[3:5]} {d[5:8]} {d[8:10]} {d[10:12]}"
        return self.phone