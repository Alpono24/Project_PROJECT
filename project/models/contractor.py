from django.db import models
from django.core.validators import RegexValidator, EmailValidator


class Contractor(models.Model):
    """
    Модель: Модель подрядчика
    """
    name = models.CharField(max_length=100, verbose_name="Подрядчик")
    logo = models.ImageField(upload_to='images/logo_contractors/', null=True, blank=True, verbose_name="Логотип подрядчика")
    contact_person = models.CharField(max_length=100, blank=True, null=True, verbose_name="Контактное лицо")
    phone_number = models.CharField(max_length=20,blank=True, null=True,
        validators=[
            RegexValidator(r'^(\+\d{1,3}|\d)(\s|-|\.)?\d{3}(\s|-|\.)?\d{3}(\s|-|\.)?\d{4}$', message="Номер телефона введен некорректно.")
        ], verbose_name="Телефон",)
    email = models.EmailField(validators=[EmailValidator(message="Некорректный e-mail.")], blank=True, null=True, verbose_name="Электронная почта")
    address = models.TextField(blank=True, null=True, verbose_name="Адрес")

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    description = models.TextField(blank=True, null=True, verbose_name="Описание")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '2. Подрядчик'
        verbose_name_plural = '2. Подрядчики'
