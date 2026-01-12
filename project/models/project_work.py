from django.db import models
from django.core.validators import MinValueValidator
from .work_code_name import WorkCodeName
from .contractor import Contractor


class ProjectWork(models.Model):
    """
    Модель: Главный экран
    """
    work_code_name = models.ForeignKey(WorkCodeName, on_delete=models.PROTECT, verbose_name="Код и наименование работы")
    code_duplication = models.CharField(max_length=30,verbose_name="Код работы")

    contractor = models.ForeignKey(Contractor, on_delete=models.PROTECT, verbose_name="Подрядчик")

    volume_planned = models.FloatField(default=0, validators=[MinValueValidator(0)], verbose_name="Объем-план")

    start_plan = models.DateTimeField(null=True, blank=True, verbose_name="Начало-план")
    start_fact = models.DateTimeField(null=True, blank=True, verbose_name="Начало-факт")
    end_plan = models.DateTimeField(null=True, blank=True, verbose_name="Окончание-план")
    end_fact = models.DateTimeField(null=True, blank=True, verbose_name="Окончание-факт")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")



    @property
    def volume_fact(self):
        """Вычисляет фактический выполненный объем работ
        В работе!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
        """
        return 0

    @property
    def volume_plan(self):
        """Вычисляет плановый объем работ
        В работе!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
        """
        return 0

    @property
    def percent_complete(self):
        """Вычисляет процент выполнения работы"""
        if self.volume_planned is not None and self.volume_planned > 0:
            return round((self.volume_fact / self.volume_planned) * 100, 2)
        return 0

    @property
    def duration_plan(self):
        """Возвращает плановую продолжительность работ"""
        if self.start_plan and self.end_plan:
            return self.end_plan - self.start_plan
        return None

    @property
    def duration_fact(self):
        """Возвращает фактическую продолжительность работ"""
        if self.start_fact and self.end_fact:
            return self.end_fact - self.start_fact
        return None

    def __str__(self):
        return (f"{self.work_code_name}")

    class Meta:
        verbose_name = '1. Главный экран'
        verbose_name_plural = '1. Главный экран'
