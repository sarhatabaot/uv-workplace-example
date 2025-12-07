"""Module 2 - Uses lib1 for calculation functionality."""

from lib1 import calculate_sum, DataProcessor

def run():
    """Run module2 functionality."""
    result = calculate_sum(10, 20)
    print(f"Sum calculated by Module 2: {result}")
    
    processor = DataProcessor(prefix="[MODULE2] ")
    message = processor.process("Computing results...")
    print(message)

if __name__ == "__main__":
    run()
