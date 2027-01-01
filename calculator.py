class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero!"


cal = Calculator()
print("Addition:", cal.add(10, 5))
print("Subtraction:", cal.subtract(10, 5))
print("Multiplication:", cal.multiply(10, 5))
print("Division:", cal.divide(10, 5))
                
                
        
    