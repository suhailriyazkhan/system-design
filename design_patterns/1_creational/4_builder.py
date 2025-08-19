"""
Builder Pattern
Definition:
Separates the construction of a complex object from its representation so that the same construction process can create different representations.
"""


# Example
class Product:
	def __init__(self):
		self.parts = []

class Builder:
	def build_part(self):
		pass

class ConcreteBuilder(Builder):
	def __init__(self):
		self.product = Product()
	def build_part(self):
		self.product.parts.append("part")
	def get_result(self):
		return self.product

class Director:
	def __init__(self, builder):
		self.builder = builder
	def construct(self):
		self.builder.build_part()

# Usage
builder = ConcreteBuilder()
director = Director(builder)
director.construct()
product = builder.get_result()


