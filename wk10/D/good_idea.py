# D = Dependency Inversion Principle (DIP)
#โมดูลระดับสูงไม่ควรขึ้นกับโมดูลระดับต่ำ ทั้งคู่ควรขึ้นอยู่กับ Abstractions (นามธรรม) [10]
from abc import ABC, abstractmethod

class Database(ABC):
    @abstractmethod
    def save(self, data):
        pass

class MySQLDatabase(Database):
    def save(self, data):
        print("saving data to mysql db")

class PostgreSQLDatabase(Database):
    def save(self, data):
        print("Saving data to postreSQL db")

class App:
    def __init__(self, database: Database):
        self.database = database

    def save_data(self, data):
        self.database.save(data)