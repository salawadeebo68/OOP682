from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QListWidget, QWidget
from services.interfaces import ILogSource

class MainWindow(QMainWindow):
    def __init__(self, source: ILogSource):
        super().__init__()
        self.source = source
        self.setWindowTitle("OCP Challenge - CSV Reader")
        self.init_ui()
        self.load_data()

    def init_ui(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)
        
        self.list_widget = QListWidget()
        self.layout.addWidget(self.list_widget)

    def load_data(self):
        logs = self.source.get_logs()
        self.list_widget.addItems(logs)