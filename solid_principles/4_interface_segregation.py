"""
Interface Segregation Principle (ISP)
Definition:
Clients should not be forced to depend on interfaces they do not use.
"""

# Example
class Printer:
    def print_document(self, document):
        pass

class Scanner:
    def scan_document(self, document):
        pass

class MultiFunctionDevice(Printer, Scanner):
    def print_document(self, document):
        print(f"Printing {document}")
    def scan_document(self, document):
        print(f"Scanning {document}")

"""
Explanation:
Instead of having one large interface with unrelated methods, split them into smaller, specific interfaces.
Clients only implement what they need.
"""
