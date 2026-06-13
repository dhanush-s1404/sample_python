import math

class Calculator:

    def __init__(self):
        self.history = []

    def calculate(self, choice, num1, num2=None):

        if choice == 1:
            result = num1 + num2

        elif choice == 2:
            result = num1 - num2

        elif choice == 3:
            result = num1 * num2

        elif choice == 4:
            if num2 == 0:
                raise ZeroDivisionError(
                    "Cannot divide by zero"
                )
            result = num1 / num2

        elif choice == 5:
            result = num1 ** num2

        elif choice == 6:
            if num1 < 0:
                raise ValueError(
                    "Square root of negative number not possible"
                )
            result = math.sqrt(num1)

        else:
            raise ValueError("Invalid Choice")

        self.history.append(result)
        return result

    def show_history(self):
        print("\nCalculation History")
        for i, value in enumerate(self.history, 1):
            print(f"{i}. {value}")


calc = Calculator()

while True:

    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. History")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 8:
            print("Calculator Closed")
            break

        if choice == 7:
            calc.show_history()
            continue

        if choice == 6:
            num = float(input("Enter number: "))
            print("Result =", calc.calculate(choice, num))

        else:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            print(
                "Result =",
                calc.calculate(choice, num1, num2)
            )

    except Exception as e:
        print("Error:", e)