# โมดูลระดับสูงไม่ควรขึ้นกับโมดูลระดับต่ำ ทั้งคู่ควรขึ้นอยู่กับ Abstractions (นามธรรม) [10]
# D = Dependency Inversion Principle (DIP)

class App:
    def __init__(self, MySQLDatabase):
        self.db = MySQLDatabase()
    def save_data(self, data):
        self.database.save(data)

class MySQLDatabase:
    def save(self, data):
        print("saving data")

app = App()
app.save_data("Import data ja")

