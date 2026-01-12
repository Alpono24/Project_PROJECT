from django.db import models

class ConstructionObject(models.Model):
    """
    Модель: Объекты
    """
    name = models.CharField(max_length=255, verbose_name="Название")
    address = models.CharField(blank=True, null=True, max_length=255, verbose_name="Адрес")
    description = models.TextField(blank=True, null=True, verbose_name="Описание")

    photos = models.ImageField(upload_to='images/construction_objects/', null=True, blank=True, verbose_name="Фотографии объекта")
    readiness_status = models.CharField(max_length=50, verbose_name="Стадия возведения", choices=[
        ('NOT STARTED', 'Не начато'),
        ('PLANNING', 'Проектирование'),
        ('CONSTRUCTION', 'Строительство'),
        ('FINISHING', 'Завершение'),
        ('COMPLETED', 'Завершено'),
    ], default='NOT STARTED')

    construction_features = models.TextField(blank=True, null=True, verbose_name="Особенности конструкции")
    technical_characteristics = models.TextField(blank=True, null=True, verbose_name="Технические характеристики")

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")


    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '3. Объект'
        verbose_name_plural = '3. Объекты'
        ordering = ['name']