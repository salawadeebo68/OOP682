import csv
from typing import List
from .interfaces import ILogSource # สมมติว่าเก็บ Interface ไว้ที่นี่

class CsvLogSource(ILogSource):
    def __init__(self, filepath: str):
        self.filepath = filepath

    def get_logs(self) -> List[str]:
        try:
            logs = []
            with open(self.filepath, mode='r', encoding='utf-8') as f:
                # อ่าน CSV (สมมติว่า log อยู่ใน Column แรก)
                reader = csv.reader(f)
                for row in reader:
                    if row:
                        logs.append(" | ".join(row)) # รวมทุก column ด้วย separator
            return logs
        except FileNotFoundError:
            return ["Error: CSV File not found"]
        except Exception as e:
            return [f"Error reading CSV: {str(e)}"]