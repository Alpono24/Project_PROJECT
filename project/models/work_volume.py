from django.db import models
from .work_code_name import WorkCodeName


class WorkVolumePlanFact(models.Model):
    """
    Модель: План-факт объемов работ
    """

    work_code_name = models.ForeignKey(WorkCodeName, on_delete=models.CASCADE, max_length=255, verbose_name="Название работы")

    volume_fact = models.FloatField(null=True, blank=True, verbose_name="Фактический объем")
    volume_plan = models.FloatField(null=True, blank=True, verbose_name="Плановый объем")
    date = models.DateField(verbose_name="Дата")

    def __str__(self):
        return f"{self.work_code_name} Факт: {self.volume_fact}; План: {self.volume_plan};"

    class Meta:
        verbose_name = '8. План-факт работ'
        verbose_name_plural = '8. План-факт работ'