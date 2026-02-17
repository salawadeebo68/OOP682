# I Interface Segregation Principle (ISP)
class Machin:
    def priont(self, document):
        pass
    def scan(self, document):
        pass
    def fax(self, document):
        pass

class OldPrinter(Machin ):
    def print(self, document):
        print("Print doucment")
    def scan(self, document):
        raise NotImplemented("this printer cant scan")
    def fax(self, document):
        raise NotImplemented("this printer cant fax")