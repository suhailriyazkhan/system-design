"""
Factory Method Design Pattern:
Defines an interface for creating an object, but lets subclasses decide which class to instantiate.

This example demonstrates the Factory Method pattern, which allows a class to defer instantiation to subclasses. 
The base class declares a factory method for creating objects, but the actual creation is handled by subclasses. 
This pattern is useful for designing frameworks and libraries where the exact type of object to create is determined by the client code.
"""

from abc import ABC, abstractmethod

class Dialog(ABC):
	@abstractmethod
	def create_button(self):
		# .. (called "Ellipsis") is often used as a placeholder for code that will be implemented later.
		...

	def render(self):
		btn = self.create_button()
		btn.on_click(lambda: print("Clicked!"))
		btn.draw()

class Button(ABC):
	@abstractmethod
	def draw(self):
		...
 
	def on_click(self, fn):
		self._handler = fn

class HTMLButton(Button):
	def draw(self):
		print("<button>OK</button>")

class WebDialog(Dialog):
	def create_button(self):
		return HTMLButton()

dlg = WebDialog()
dlg.render()

