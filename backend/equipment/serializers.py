"""
Serializers for Equipment API.
"""
from rest_framework import serializers
from .models import Equipment, EquipmentDataset, DatasetSummary


class EquipmentSerializer(serializers.ModelSerializer):
    """Serializer for Equipment model."""
    class Meta:
        model = Equipment
        fields = ['id', 'name', 'equipment_type', 'flowrate', 'pressure', 'temperature']


class DatasetSummarySerializer(serializers.ModelSerializer):
    """Serializer for DatasetSummary model."""
    class Meta:
        model = DatasetSummary
        fields = ['total_equipment', 'avg_flowrate', 'avg_pressure', 'avg_temperature', 'equipment_types']


class EquipmentDatasetSerializer(serializers.ModelSerializer):
    """Serializer for EquipmentDataset model."""
    equipment = EquipmentSerializer(many=True, read_only=True)
    summary = DatasetSummarySerializer(read_only=True)
    
    class Meta:
        model = EquipmentDataset
        fields = ['id', 'name', 'uploaded_at', 'equipment', 'summary']


class CSVUploadSerializer(serializers.Serializer):
    """Serializer for CSV file upload."""
    file = serializers.FileField()
    name = serializers.CharField(max_length=255, required=False)
    
    def validate_file(self, value):
        """Validate that the uploaded file is CSV."""
        if not value.name.endswith('.csv'):
            raise serializers.ValidationError("File must be a CSV file.")
        return value
