from .models import Contractor, ParentWork, ChildWork, ProjectWork, Unit, ConstructionObject, WorkCodeName, \
    WorkVolumePlanFact
from django.contrib import admin



# Представление модели подрядчика в админке
@admin.register(Contractor)
class ContractorAdmin(admin.ModelAdmin):
    list_display = ('name', 'logo', 'contact_person', 'phone_number', 'email')
    search_fields = ('name', 'contact_person', 'email')
    list_filter = ('created_at',)
    ordering = ('name',)



# Представление объекта
@admin.register(ConstructionObject)
class ConstructionObjectAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'address', 'readiness_status'
    )
    search_fields = ('name', 'address')
    list_filter = ('readiness_status',)
    fieldsets = [
        ("Основная информация", {'fields': ('name', 'address', 'description')}),
        ("Файлы и фотографии", {'fields': ('photos',)}),
        ("Готовность объекта", {'fields': ('readiness_status',)}),
        ("Конструктивные особенности", {'fields': ('construction_features', 'technical_characteristics')}),
    ]
    ordering = ['name']



# Представление родительных видов работ
@admin.register(ParentWork)
class ParentWorkAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'updated_at')
    search_fields = ('name',)
    ordering = ('name',)



# Представление детализированных видов работ
@admin.register(ChildWork)
class ChildWorkAdmin(admin.ModelAdmin):
    list_display = ('parent_work', 'name', 'created_at', 'updated_at')
    list_filter = ('parent_work',)
    search_fields = ('name',)
    ordering = ('parent_work', 'name')



# Представление единиц измерения
@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at', 'updated_at')
    search_fields = ('name', 'description')
    list_filter = ()
    ordering = ('name',)



# Представление Перечень объявленных работ
@admin.register(WorkCodeName)
class WorkCodeNameAdmin(admin.ModelAdmin):
    list_display = ['name_object', 'code_id', 'work_name', 'unit', 'parent_work', 'child_work', 'created_at', 'updated_at']
    search_fields = ['work_name', 'code_id']
    list_filter = ['name_object', 'parent_work', 'child_work']
    ordering = ['code_id']



# Представление Главный экран
@admin.register(ProjectWork)
class ProjectWorkAdmin(admin.ModelAdmin):
    list_display = (
        'work_code_name',
        'code_duplication',
        'contractor',
        'volume_planned',
        'volume_fact',
        'percent_complete',
        'start_plan',
        'end_plan',
        'duration_plan',
        'start_fact',
        'end_fact',
        'duration_fact',
    )
    readonly_fields = ('percent_complete', 'duration_plan', 'duration_fact')
    list_filter = ()
    search_fields = ('work_code_name', 'contractor__name')
    ordering = ('work_code_name',)

    fieldsets = (
        ("Основное", {'fields': ('work_code_name', 'code_duplication', 'contractor', 'volume_planned')}),
        ("Время выполнения", {'fields': ('start_plan', 'start_fact', 'end_plan', 'end_fact')}),
        ("Статистика выполнения", {'fields': ('percent_complete', 'duration_plan', 'duration_fact')})
    )



# Представление плановых и выполняемы работ
@admin.register(WorkVolumePlanFact)
class WorkVolumePlanFactAdmin(admin.ModelAdmin):
    list_display = ('work_code_name', 'volume_fact', 'volume_plan', 'date')
    search_fields = ('work_code_name__name',)
    ordering = ('date',)
    readonly_fields = ()
    list_filter = ('work_code_name', 'date')

    fieldsets = (
        ("Основные поля", {
            'fields': ('work_code_name', 'volume_fact', 'volume_plan', 'date'),
        }),
    )