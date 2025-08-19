"""
Abstract Factory Design Pattern:
Provides an interface for creating families of related or dependent objects without
specifying their concrete classes.

This example demonstrates the Abstract Factory pattern, 
which provides an interface for creating families of related or dependent objects without specifying their concrete classes.
It is useful when products in a family are designed to work together and you want to enforce this relationship in your code.
"""

from abc import ABC, abstractmethod

# Abstract Products
class Button(ABC):
    @abstractmethod
    def paint(self): pass

class Checkbox(ABC):
    @abstractmethod
    def paint(self): pass

# Concrete Products
class WindowsButton(Button):
    def paint(self): print("Windows Button")

class WindowsCheckbox(Checkbox):
    def paint(self): print("Windows Checkbox")

class MacButton(Button):
    def paint(self): print("Mac Button")

class MacCheckbox(Checkbox):
    def paint(self): print("Mac Checkbox")

# Abstract Factory
class GUIFactory(ABC):
    @abstractmethod
    def create_button(self): pass
    @abstractmethod
    def create_checkbox(self): pass

# Concrete Factories
class WindowsFactory(GUIFactory):
    def create_button(self): return WindowsButton()
    def create_checkbox(self): return WindowsCheckbox()

class MacFactory(GUIFactory):
    def create_button(self): return MacButton()
    def create_checkbox(self): return MacCheckbox()

# Client code
factory = WindowsFactory()  # Change to MacFactory() for Mac
button = factory.create_button()
checkbox = factory.create_checkbox()
button.paint()
checkbox.paint()