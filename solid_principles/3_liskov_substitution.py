"""
Liskov Substitution Principle (LSP)
Definition:
Objects of a superclass should be replaceable with objects of a subclass without affecting the correctness of the program.
"""

# Example
class Bird:
    def fly(self):
        print("Flying")

class Sparrow(Bird):
    def fly(self):
        print("Sparrow flying")

class Ostrich(Bird):
    def fly(self):
        raise Exception("Ostrich can't fly")

"""
Explanation:
If a subclass (like `Ostrich`) cannot fulfill the contract of the superclass (`Bird`), it violates LSP.
Subclasses should be able to substitute the superclass without unexpected behavior.
"""
