class ScientificCalculator:
    def __init__(self):
        self.history = []

    def add(self, num1, num2):
        result = num1 + num2
        self.history.append(f"Added {num1} and {num2}, result = {result}")
        return result

    def subtract(self, num1, num2):
        result = num1 - num2
        self.history.append(f"Subtracted {num2} from {num1}, result = {result}")
        return result

    def multiply(self, num1, num2):
        result = num1 * num2
        self.history.append(f"Multiplied {num1} and {num2}, result = {result}")
        return result

    def divide(self, num1, num2):
        if num2 == 0:
            raise ValueError("Cannot divide by zero")
        result = num1 / num2
        self.history.append(f"Divided {num1} by {num2}, result = {result}")
        return result

    def power(self, num1, num2):
        result = num1 ** num2
        self.history.append(f"Raised {num1} to the power of {num2}, result = {result}")
        return result

    def sqrt(self, num):
        if num < 0:
            raise ValueError("Cannot calculate square root of negative number")
        result = num ** 0.5
        self.history.append(f"Calculated square root of {num}, result = {result}")
        return result

    def sin(self, num):
        result = __import__("math").sin(num)
        self.history.append(f"Calculated sine of {num}, result = {result}")
        return result

    def cos(self, num):
        result = __import__("math").cos(num)
        self.history.append(f"Calculated cosine of {num}, result = {result}")
        return result

    def tan(self, num):
        result = __import__("math").tan(num)
        self.history.append(f"Calculated tangent of {num}, result = {result}")
        return result

    def print_history(self):
        for item in self.history:
            print(item)

def main():
    calculator = ScientificCalculator()
    while True:
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square root")
        print("7. Sine")
        print("8. Cosine")
        print("9. Tangent")
        print("10. Print history")
        print("11. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print(f"Result: {calculator.add(num1, num2)}")
        elif choice == "2":
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print(f"Result: {calculator.subtract(num1, num2)}")
        elif choice == "3":
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print(f"Result: {calculator.multiply(num1, num2)}")
        elif choice == "4":
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            try:
                print(f"Result: {calculator.divide(num1, num2)}")
            except ValueError as e:
                print(str(e))
        elif choice == "5":
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print(f"Result: {calculator.power(num1, num2)}")
        elif choice == "6":
            num = float(input("Enter number: "))
            try:
                print(f"Result: {calculator.sqrt(num)}")
            except ValueError as e:
                print(str(e))
        elif choice == "7":
            num = float(input("Enter number: "))
            print(f"Result: {calculator.sin(num)}")
        elif choice == "8":
            num = float(input("Enter number: "))
            print(f"Result: {calculator.cos(num)}")
        elif choice == "9":
            num = float(input("Enter number: "))
            print(f"Result: {calculator.tan(num)}")
        elif choice == "10":
            calculator.print_history()
        elif choice == "11":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()