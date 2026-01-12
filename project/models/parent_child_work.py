from django.db import models

class ParentWork(models.Model):
    """
    Модель: Родительская категория работ
    """
    name = models.CharField(max_length=100, verbose_name="Категория работ")

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '5. Категория работы'
        verbose_name_plural = '5. Категории работ'


class ChildWork(models.Model):
    """
    Модель: Детализация категории работ
    """
    parent_work = models.ForeignKey(ParentWork, on_delete=models.CASCADE, related_name='child_works', verbose_name="Категория работ")
    name = models.CharField(max_length=100, verbose_name="Вид работ")

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    def __str__(self):
        return f"{self.name}"

    class Meta:
        verbose_name = '6. Подкатегория работы'
        verbose_name_plural = '6. Подкатегории работ'