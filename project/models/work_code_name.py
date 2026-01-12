from django.db import models
from .unit import Unit
from .object import ConstructionObject
from .parent_child_work import ParentWork, ChildWork

class WorkCodeName(models.Model):
    """
    Модель: Перечень объявленных работ
    """
    name_object = models.ForeignKey(ConstructionObject, on_delete=models.PROTECT, max_length=100, verbose_name="Объект")
    code_id = models.CharField(max_length=100, verbose_name="Код работы")
    work_name = models.CharField(max_length=255, verbose_name="Наименование работы")
    unit = models.ForeignKey(Unit, on_delete=models.PROTECT, verbose_name="Ед. изм.", default=None)
    parent_work = models.ForeignKey(ParentWork, on_delete=models.CASCADE, verbose_name="Категория работы")
    child_work = models.ForeignKey(ChildWork, on_delete=models.CASCADE, verbose_name="Подкатегория работы")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    def __str__(self):
        return f'Объект: {self.name_object}; Код работы: {self.code_id}; Наименование работы: {self.work_name}; Ед. изм.: {self.unit};'

    # def __str__(self):
    #     return f'Объект: {self.work_name};'

    class Meta:
        verbose_name = '7. Перечень работ'
        verbose_name_plural = '7. Перечень работ'
        unique_together = ('name_object', 'work_name', 'code_id')