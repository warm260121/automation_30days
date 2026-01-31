# src/calculator.py
"""待测试的计算器类"""

class Calculator:
    def __init__(self):
        self.memory = 0
    
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    def add_to_memory(self, value):
        self.memory += value
        return self.memory
    
    def clear_memory(self):
        self.memory = 0
    
    def is_even(self, number):
        return number % 2 == 0