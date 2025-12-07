"""Shared library used by module1 and module2."""

def greet(name: str) -> str:
    """Generate a greeting message."""
    return f"Hello, {name}!"

def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers."""
    return a + b

class DataProcessor:
    """A shared utility class for data processing."""
    
    def __init__(self, prefix: str = ""):
        self.prefix = prefix
    
    def process(self, data: str) -> str:
        """Process data with the configured prefix."""
        return f"{self.prefix}{data}".strip()
