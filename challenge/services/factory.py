from .mock_source import MockLogSource
from .file_source import FileLogSource
from .csv_source import CsvLogSource 

class SourceFactory:
    @staticmethod
    def create_source(source_type: str):
        if source_type == "mock":
            return MockLogSource()
        elif source_type == "file":
            return FileLogSource("logs.txt")
        elif source_type == "csv":
            return CsvLogSource("logs.csv") # ตรวจสอบว่ามีไฟล์ logs.csv ในเครื่องแล้ว
        else:
            raise ValueError(f"Unknown source type: {source_type}")