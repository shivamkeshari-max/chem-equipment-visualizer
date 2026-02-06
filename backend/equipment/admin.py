"""
Admin configuration for Equipment app.
"""
from django.contrib import admin
from .models import Equipment, EquipmentDataset, DatasetSummary


@admin.register(EquipmentDataset)
class EquipmentDatasetAdmin(admin.ModelAdmin):
    list_display = ['name', 'uploaded_at']
    search_fields = ['name']
    readonly_fields = ['uploaded_at']


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'equipment_type', 'flowrate', 'pressure', 'temperature', 'dataset']
    search_fields = ['name', 'equipment_type']
    list_filter = ['equipment_type', 'dataset']


@admin.register(DatasetSummary)
class DatasetSummaryAdmin(admin.ModelAdmin):
    list_display = ['dataset', 'total_equipment', 'avg_flowrate', 'avg_pressure', 'avg_temperature']
    readonly_fields = ['dataset', 'total_equipment', 'avg_flowrate', 'avg_pressure', 'avg_temperature', 'equipment_types']
