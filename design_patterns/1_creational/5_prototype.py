"""
Prototype Design Pattern
Definition: The Prototype pattern creates new objects by copying an existing object, known as the prototype. 
This is useful when object creation is costly or complex, and you want to avoid creating objects from scratch.
"""


import copy

class Prototype:
	def __init__(self, value):
		self.value = value

	def clone(self):
		"""Return a copy of this object."""
		return copy.deepcopy(self)

# Example usage
if __name__ == "__main__":
	original = Prototype(42)
	clone1 = original.clone()
	clone2 = original.clone()
	clone1.value = 100
	print(f"Original value: {original.value}")
	print(f"Clone1 value: {clone1.value}")
	print(f"Clone2 value: {clone2.value}")
