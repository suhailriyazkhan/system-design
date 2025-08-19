"""
Dependency Inversion Principle (DIP)
Definition:
High-level modules should not depend on low-level modules. Both should depend on abstractions.
Abstractions should not depend on details. Details should depend on abstractions.
"""

# Example
class Database:
    def save(self, data):
        print(f"Saving {data} to database")

class FileStorage:
    def save(self, data):
        print(f"Saving {data} to file")

class DataSaver:
    def __init__(self, storage):
        self.storage = storage
    def save(self, data):
        self.storage.save(data)

# Usage
saver = DataSaver(Database())
saver.save("info")

"""
Explanation:
`DataSaver` depends on an abstraction (any object with a `save` method), not a concrete implementation.
This makes the code flexible and easier to change or extend.
"""
