from django.db import models

class Unit(models.Model):
    """
    Модель: Единицы измерения объемов работ
    """
    name = models.CharField(max_length=10, unique=True, verbose_name="Ед. изм.")
    description = models.TextField(blank=True, null=True, verbose_name="Описание")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")


    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '4. Единица измерения'
        verbose_name_plural = '4. Единицы измерения'