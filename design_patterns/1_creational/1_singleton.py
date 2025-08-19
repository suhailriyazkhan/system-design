
"""
Singleton Design Pattern:
Ensures a class has only one instance and provides a global access point.

This example demonstrates the Singleton pattern, which restricts the instantiation of a class to one object. 
It is useful when exactly one object is needed to coordinate actions across the system. The class keeps track of its sole instance and returns it whenever a new object is requested.
"""

class Singleton:
    _instance = None
    def __new__(cls, *a, **kw):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance
    
cfg1 = Singleton()
cfg2 = Singleton()
assert cfg1 is cfg2