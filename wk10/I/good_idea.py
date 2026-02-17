# I Interface Segregation Principle (ISP)

from abc import abstractmethod

class Printer:
    @abstractmethod
    def printer(self, document):
        pass

class Scanner:
    @abstractmethod
    def scan(self, document):
        pass

class Fax:
    @abstractmethod
    def fax(self, document):
        pass

class MultiFunctionPrinter(Printer, Scanner, Fax):
    def print(self, document):
        print("printing document")
    def scan(self, document):
        print("scaning document")
    def fax(self, document):
        print("Fixing document")