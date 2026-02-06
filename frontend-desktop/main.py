#!/usr/bin/env python
"""
Chemical Equipment Parameter Visualizer - Desktop Application
PyQt5-based desktop application for visualizing chemical equipment data
"""

import sys
import json
import requests
from datetime import datetime
from pathlib import Path

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTabWidget,
    QPushButton, QFileDialog, QTableWidget, QTableWidgetItem, QLabel, QComboBox,
    QStatusBar, QProgressBar, QMessageBox, QSplitter
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QIcon, QColor
from PyQt5.QtChart import QChart, QChartView, QBarSeries, QBarSet, QBarCategoryAxis, QValueAxis
from PyQt5.QtCore import QPointF

import matplotlib.pyplot as plt
import matplotlib
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import pandas as pd

API_BASE_URL = 'http://localhost:8000/api'

class UploadWorker(QThread):
    """Worker thread for file uploads"""
    uploadProgress = pyqtSignal(int)
    uploadFinished = pyqtSignal(dict)
    uploadError = pyqtSignal(str)

    def __init__(self, file_path):
        super().__init__()
        self.file_path = file_path

    def run(self):
        try:
            with open(self.file_path, 'rb') as f:
                files = {'file': f}
                data = {'name': Path(self.file_path).stem}
                response = requests.post(
                    f'{API_BASE_URL}/datasets/upload_csv/',
                    files=files,
                    data=data
                )
                response.raise_for_status()
                self.uploadFinished.emit(response.json())
        except Exception as e:
            self.uploadError.emit(str(e))


class DataFetchWorker(QThread):
    """Worker thread for fetching data"""
    dataFetched = pyqtSignal(dict)
    dataError = pyqtSignal(str)

    def __init__(self, endpoint):
        super().__init__()
        self.endpoint = endpoint

    def run(self):
        try:
            response = requests.get(self.endpoint)
            response.raise_for_status()
            self.dataFetched.emit(response.json())
        except Exception as e:
            self.dataError.emit(str(e))


class ChemicalEquipmentVisualizer(QMainWindow):
    """Main application window"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle('Chemical Equipment Parameter Visualizer')
        self.setGeometry(100, 100, 1400, 900)
        self.current_dataset = None
        self.current_equipment = []
        self.init_ui()
        self.load_latest_dataset()

    def init_ui(self):
        """Initialize the user interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Header
        header_layout = QHBoxLayout()
        title = QLabel('🧪 Chemical Equipment Parameter Visualizer')
        title.setFont(QFont('Arial', 18, QFont.Bold))
        header_layout.addWidget(title)
        header_layout.addStretch()

        upload_btn = QPushButton('📁 Upload CSV')
        upload_btn.clicked.connect(self.upload_file)
        header_layout.addWidget(upload_btn)

        refresh_btn = QPushButton('🔄 Refresh')
        refresh_btn.clicked.connect(self.load_latest_dataset)
        header_layout.addWidget(refresh_btn)

        main_layout.addLayout(header_layout)

        # Dataset selector
        dataset_layout = QHBoxLayout()
        dataset_layout.addWidget(QLabel('Dataset:'))
        self.dataset_combo = QComboBox()
        self.dataset_combo.currentIndexChanged.connect(self.on_dataset_changed)
        dataset_layout.addWidget(self.dataset_combo)
        dataset_layout.addStretch()
        main_layout.addLayout(dataset_layout)

        # Tab widget for different views
        self.tabs = QTabWidget()

        # Statistics Tab
        self.statistics_tab = QWidget()
        self.init_statistics_tab()
        self.tabs.addTab(self.statistics_tab, '📊 Statistics')

        # Charts Tab
        self.charts_tab = QWidget()
        self.init_charts_tab()
        self.tabs.addTab(self.charts_tab, '📈 Charts')

        # Data Table Tab
        self.table_tab = QWidget()
        self.init_table_tab()
        self.tabs.addTab(self.table_tab, '📋 Data Table')

        main_layout.addWidget(self.tabs)

        # Progress bar
        self.progress = QProgressBar()
        self.progress.setVisible(False)
        main_layout.addWidget(self.progress)

        # Status bar
        self.status = QStatusBar()
        self.setStatusBar(self.status)
        self.status.showMessage('Ready')

    def init_statistics_tab(self):
        """Initialize statistics tab"""
        layout = QVBoxLayout(self.statistics_tab)
        self.stats_label = QLabel('No data loaded')
        self.stats_label.setFont(QFont('Arial', 11))
        layout.addWidget(self.stats_label)
        layout.addStretch()

    def init_charts_tab(self):
        """Initialize charts tab"""
        layout = QVBoxLayout(self.charts_tab)

        # Create matplotlib figures
        self.figure = Figure(figsize=(12, 8))
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)

    def init_table_tab(self):
        """Initialize data table tab"""
        layout = QVBoxLayout(self.table_tab)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            'Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature'
        ])
        self.table.horizontalHeader().setStretchLastSection(False)
        layout.addWidget(self.table)

    def upload_file(self):
        """Handle file upload"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            'Select CSV File',
            '',
            'CSV Files (*.csv)'
        )

        if file_path:
            self.progress.setVisible(True)
            self.progress.setRange(0, 0)  # Indeterminate progress
            self.status.showMessage('Uploading file...')

            self.upload_worker = UploadWorker(file_path)
            self.upload_worker.uploadFinished.connect(self.on_upload_finished)
            self.upload_worker.uploadError.connect(self.on_upload_error)
            self.upload_worker.start()

    def on_upload_finished(self, data):
        """Handle successful upload"""
        self.progress.setVisible(False)
        self.current_dataset = data
        self.load_datasets()
        self.display_statistics()
        self.display_charts()
        self.display_table()
        self.status.showMessage('File uploaded successfully')
        QMessageBox.information(self, 'Success', 'File uploaded and processed successfully!')

    def on_upload_error(self, error):
        """Handle upload error"""
        self.progress.setVisible(False)
        self.status.showMessage('Upload failed')
        QMessageBox.critical(self, 'Error', f'Upload failed: {error}')

    def load_latest_dataset(self):
        """Load the latest dataset"""
        self.progress.setVisible(True)
        self.progress.setRange(0, 0)
        self.status.showMessage('Loading datasets...')

        worker = DataFetchWorker(f'{API_BASE_URL}/datasets/list_all/')
        worker.dataFetched.connect(self.on_datasets_loaded)
        worker.dataError.connect(self.on_fetch_error)
        worker.start()

    def on_datasets_loaded(self, data):
        """Handle datasets loaded"""
        self.progress.setVisible(False)
        self.load_datasets_from_data(data)
        if data:
            self.current_dataset = data[0]
            self.display_statistics()
            self.display_charts()
            self.display_table()

    def load_datasets_from_data(self, datasets):
        """Load datasets into combo box"""
        self.dataset_combo.blockSignals(True)
        self.dataset_combo.clear()

        for dataset in datasets:
            self.dataset_combo.addItem(
                f"{dataset['name']} - {dataset['uploaded_at'][:10]}",
                dataset
            )

        self.dataset_combo.blockSignals(False)
        self.status.showMessage(f'Loaded {len(datasets)} dataset(s)')

    def on_fetch_error(self, error):
        """Handle fetch error"""
        self.progress.setVisible(False)
        self.status.showMessage('Failed to load datasets')

    def on_dataset_changed(self):
        """Handle dataset selection change"""
        data = self.dataset_combo.currentData()
        if data:
            self.current_dataset = data
            self.display_statistics()
            self.display_charts()
            self.display_table()

    def display_statistics(self):
        """Display dataset statistics"""
        if not self.current_dataset:
            return

        summary = self.current_dataset.get('summary', {})
        equipment_count = summary.get('total_equipment', 0)
        avg_flowrate = summary.get('avg_flowrate', 0)
        avg_pressure = summary.get('avg_pressure', 0)
        avg_temperature = summary.get('avg_temperature', 0)

        equipment_types = summary.get('equipment_types', {})
        types_text = '\n'.join([f'  • {k}: {v}' for k, v in equipment_types.items()])

        stats_text = f"""
        <h3>{self.current_dataset.get('name', 'Unknown Dataset')}</h3>
        <p><b>Total Equipment:</b> {equipment_count}</p>
        <p><b>Average Flowrate:</b> {avg_flowrate:.2f}</p>
        <p><b>Average Pressure:</b> {avg_pressure:.2f}</p>
        <p><b>Average Temperature:</b> {avg_temperature:.2f}</p>
        <p><b>Equipment Types:</b></p>
        <pre>{types_text}</pre>
        """

        self.stats_label.setText(stats_text)

    def display_charts(self):
        """Display charts using matplotlib"""
        if not self.current_dataset or not self.current_dataset.get('equipment'):
            return

        equipment = self.current_dataset['equipment']
        names = [e['name'] for e in equipment]
        flowrates = [e['flowrate'] for e in equipment]
        pressures = [e['pressure'] for e in equipment]
        temperatures = [e['temperature'] for e in equipment]

        self.figure.clear()

        # Flowrate
        ax1 = self.figure.add_subplot(2, 2, 1)
        ax1.plot(names, flowrates, marker='o', color='#667eea', linewidth=2)
        ax1.set_title('Flowrate Trend')
        ax1.set_ylabel('Flowrate')
        ax1.tick_params(axis='x', rotation=45)

        # Pressure
        ax2 = self.figure.add_subplot(2, 2, 2)
        ax2.bar(names, pressures, color='#764ba2', alpha=0.7)
        ax2.set_title('Pressure by Equipment')
        ax2.set_ylabel('Pressure')
        ax2.tick_params(axis='x', rotation=45)

        # Temperature
        ax3 = self.figure.add_subplot(2, 2, 3)
        ax3.bar(names, temperatures, color='#f093fb', alpha=0.7)
        ax3.set_title('Temperature by Equipment')
        ax3.set_ylabel('Temperature')
        ax3.tick_params(axis='x', rotation=45)

        # Type distribution
        ax4 = self.figure.add_subplot(2, 2, 4)
        type_counts = {}
        for e in equipment:
            e_type = e['equipment_type']
            type_counts[e_type] = type_counts.get(e_type, 0) + 1

        ax4.pie(type_counts.values(), labels=type_counts.keys(), autopct='%1.1f%%',
                colors=['#667eea', '#764ba2', '#f093fb', '#4d96ff'])
        ax4.set_title('Equipment Type Distribution')

        self.figure.tight_layout()
        self.canvas.draw()

    def display_table(self):
        """Display equipment data in table"""
        if not self.current_dataset or not self.current_dataset.get('equipment'):
            return

        equipment = self.current_dataset['equipment']
        self.table.setRowCount(len(equipment))

        for row, item in enumerate(equipment):
            self.table.setItem(row, 0, QTableWidgetItem(item['name']))
            self.table.setItem(row, 1, QTableWidgetItem(item['equipment_type']))
            self.table.setItem(row, 2, QTableWidgetItem(f"{item['flowrate']:.2f}"))
            self.table.setItem(row, 3, QTableWidgetItem(f"{item['pressure']:.2f}"))
            self.table.setItem(row, 4, QTableWidgetItem(f"{item['temperature']:.2f}"))

        self.table.resizeColumnsToContents()


def main():
    app = QApplication(sys.argv)
    window = ChemicalEquipmentVisualizer()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
