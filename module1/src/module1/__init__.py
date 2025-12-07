"""Module 1 - Uses lib1 for greeting functionality."""

from lib1 import greet, DataProcessor

def run():
    """Run module1 functionality."""
    print(greet("Module 1"))
    
    processor = DataProcessor(prefix="[MODULE1] ")
    result = processor.process("Processing data...")
    print(result)

if __name__ == "__main__":
    run()
