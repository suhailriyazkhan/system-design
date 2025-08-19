"""
Single Responsibility Principle (SRP)
Definition:
A class should have only one reason to change, meaning it should have only one job or responsibility.
"""

# Example
class Invoice:
    def __init__(self, amount):
        self.amount = amount

    def calculate_total(self):
        # ... logic to calculate total
        return self.amount

class InvoicePrinter:
    def print_invoice(self, invoice):
        print(f"Invoice amount: {invoice.calculate_total()}")

class InvoiceSaver:
    def save_to_db(self, invoice):
        # ... logic to save invoice to database
        pass

"""
Explanation:
In this example, the responsibilities are separated into different classes:
- `Invoice` handles invoice data and calculation.
- `InvoicePrinter` handles printing.
- `InvoiceSaver` handles saving to a database.
This makes the code easier to maintain and extend.
"""
