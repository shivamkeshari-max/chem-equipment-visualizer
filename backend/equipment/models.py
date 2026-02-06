"""
Models for chemical equipment data storage.
"""
from django.db import models
from django.utils import timezone
import json


class EquipmentDataset(models.Model):
    """Model to store uploaded CSV datasets."""
    name = models.CharField(max_length=255)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    file = models.FileField(upload_to='datasets/')
    
    class Meta:
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return f"{self.name} - {self.uploaded_at.strftime('%Y-%m-%d %H:%M')}"


class Equipment(models.Model):
    """Model to store individual equipment entries."""
    dataset = models.ForeignKey(EquipmentDataset, on_delete=models.CASCADE, related_name='equipment')
    name = models.CharField(max_length=255)
    equipment_type = models.CharField(max_length=100)
    flowrate = models.FloatField()
    pressure = models.FloatField()
    temperature = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.equipment_type})"
    
    def to_dict(self):
        """Convert equipment instance to dictionary."""
        return {
            'id': self.id,
            'name': self.name,
            'type': self.equipment_type,
            'flowrate': self.flowrate,
            'pressure': self.pressure,
            'temperature': self.temperature,
        }


class DatasetSummary(models.Model):
    """Model to store summary statistics for datasets."""
    dataset = models.OneToOneField(EquipmentDataset, on_delete=models.CASCADE, related_name='summary')
    total_equipment = models.IntegerField()
    avg_flowrate = models.FloatField()
    avg_pressure = models.FloatField()
    avg_temperature = models.FloatField()
    equipment_types = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Summary for {self.dataset.name}"
