"""
Views for Equipment API.
"""
import pandas as pd
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.db.models import Avg, Count
from .models import Equipment, EquipmentDataset, DatasetSummary
from .serializers import EquipmentSerializer, EquipmentDatasetSerializer, CSVUploadSerializer
import io


class EquipmentViewSet(viewsets.ModelViewSet):
    """ViewSet for Equipment model."""
    queryset = Equipment.objects.all()
    serializer_class = EquipmentSerializer
    
    def get_queryset(self):
        """Filter equipment by dataset if provided."""
        queryset = Equipment.objects.all()
        dataset_id = self.request.query_params.get('dataset_id')
        if dataset_id:
            queryset = queryset.filter(dataset_id=dataset_id)
        return queryset


class DatasetViewSet(viewsets.ModelViewSet):
    """ViewSet for EquipmentDataset model."""
    queryset = EquipmentDataset.objects.all()
    serializer_class = EquipmentDatasetSerializer
    parser_classes = (MultiPartParser, FormParser)
    
    @action(detail=False, methods=['post'])
    def upload_csv(self, request):
        """
        Upload and parse CSV file.
        Endpoint: POST /api/datasets/upload_csv/
        """
        serializer = CSVUploadSerializer(data=request.data)
        if serializer.is_valid():
            try:
                csv_file = serializer.validated_data['file']
                dataset_name = serializer.validated_data.get('name', csv_file.name.replace('.csv', ''))
                
                # Read CSV file
                csv_data = csv_file.read().decode('utf-8')
                df = pd.read_csv(io.StringIO(csv_data))
                
                # Validate required columns
                required_columns = ['Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature']
                if not all(col in df.columns for col in required_columns):
                    return Response(
                        {'error': f'CSV must contain columns: {", ".join(required_columns)}'},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                
                # Create dataset
                dataset = EquipmentDataset.objects.create(
                    name=dataset_name,
                    file=csv_file
                )
                
                # Create equipment entries from CSV
                equipment_objects = []
                for _, row in df.iterrows():
                    try:
                        equipment = Equipment(
                            dataset=dataset,
                            name=str(row['Equipment Name']).strip(),
                            equipment_type=str(row['Type']).strip(),
                            flowrate=float(row['Flowrate']),
                            pressure=float(row['Pressure']),
                            temperature=float(row['Temperature']),
                        )
                        equipment_objects.append(equipment)
                    except (ValueError, KeyError) as e:
                        dataset.delete()
                        return Response(
                            {'error': f'Error parsing CSV: {str(e)}'},
                            status=status.HTTP_400_BAD_REQUEST
                        )
                
                Equipment.objects.bulk_create(equipment_objects)
                
                # Create summary statistics
                summary_data = {
                    'total_equipment': len(equipment_objects),
                    'avg_flowrate': float(df['Flowrate'].mean()),
                    'avg_pressure': float(df['Pressure'].mean()),
                    'avg_temperature': float(df['Temperature'].mean()),
                    'equipment_types': df['Type'].value_counts().to_dict(),
                }
                
                DatasetSummary.objects.create(
                    dataset=dataset,
                    **summary_data
                )
                
                # Delete old datasets if more than 5
                old_datasets = EquipmentDataset.objects.all().order_by('-uploaded_at')[5:]
                for old_dataset in old_datasets:
                    old_dataset.delete()
                
                serializer = EquipmentDatasetSerializer(dataset)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            
            except Exception as e:
                return Response(
                    {'error': f'Error processing file: {str(e)}'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def latest(self, request):
        """
        Get the latest dataset with full details.
        Endpoint: GET /api/datasets/latest/
        """
        dataset = EquipmentDataset.objects.first()
        if dataset:
            serializer = EquipmentDatasetSerializer(dataset)
            return Response(serializer.data)
        return Response({'error': 'No datasets found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=True, methods=['get'])
    def statistics(self, request, pk=None):
        """
        Get detailed statistics for a dataset.
        Endpoint: GET /api/datasets/{id}/statistics/
        """
        try:
            dataset = EquipmentDataset.objects.get(id=pk)
            summary = dataset.summary
            
            equipment = Equipment.objects.filter(dataset=dataset)
            
            stats = {
                'dataset_id': dataset.id,
                'dataset_name': dataset.name,
                'total_equipment': summary.total_equipment,
                'avg_flowrate': summary.avg_flowrate,
                'avg_pressure': summary.avg_pressure,
                'avg_temperature': summary.avg_temperature,
                'equipment_types': summary.equipment_types,
                'flowrate_stats': {
                    'min': float(equipment.aggregate(min=models.Min('flowrate'))['min'] or 0),
                    'max': float(equipment.aggregate(max=models.Max('flowrate'))['max'] or 0),
                },
                'pressure_stats': {
                    'min': float(equipment.aggregate(min=models.Min('pressure'))['min'] or 0),
                    'max': float(equipment.aggregate(max=models.Max('pressure'))['max'] or 0),
                },
                'temperature_stats': {
                    'min': float(equipment.aggregate(min=models.Min('temperature'))['min'] or 0),
                    'max': float(equipment.aggregate(max=models.Max('temperature'))['max'] or 0),
                },
            }
            return Response(stats)
        except EquipmentDataset.DoesNotExist:
            return Response({'error': 'Dataset not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['get'])
    def list_all(self, request):
        """
        List all datasets (max 5 stored).
        Endpoint: GET /api/datasets/list_all/
        """
        datasets = EquipmentDataset.objects.all()
        serializer = EquipmentDatasetSerializer(datasets, many=True)
        return Response(serializer.data)


# Import models for the statistics view
from django.db import models
