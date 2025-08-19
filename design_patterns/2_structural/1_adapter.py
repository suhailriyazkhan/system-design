
"""
Adapter Design Pattern
Allows incompatible interfaces to work together by wrapping an existing class with a new interface.

Example:
Suppose you have a `EuropeanSocket` that provides electricity in a different format than what your device expects (`USASocket`). The `Adapter` class wraps the European socket and adapts its interface to match what the device expects.

Code Explanation:
- `USASocket` is the expected interface.
- `EuropeanSocket` is the incompatible class.
- `SocketAdapter` adapts the European socket to the USA socket interface.
"""

# Target interface
class USASocket:
	def power(self):
		return "Power from USA socket"

# Adaptee
class EuropeanSocket:
	def voltage(self):
		return "Power from European socket"

# Adapter
class SocketAdapter(USASocket):
	def __init__(self, european_socket):
		self.european_socket = european_socket
	def power(self):
		# Adapt the interface
		return self.european_socket.voltage()

# Client code
if __name__ == "__main__":
	euro_socket = EuropeanSocket()
	adapter = SocketAdapter(euro_socket)
	print(adapter.power())  # Output: Power from European socket