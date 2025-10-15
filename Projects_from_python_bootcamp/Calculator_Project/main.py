import art

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

calculator_operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculator():
    print(art.logo)
    print("Welcome to the Calculator!")
    first_number = float(input("Enter your first number: \n"))
    while True:
        try:
            operation = input("Enter an operation (+, -, *, /): \n")
            second_number = float(input("Enter your second number: \n"))

            if operation not in calculator_operations:
                raise KeyError()

            result = calculator_operations[operation](first_number, second_number)
            print(f"The result of {first_number} {operation} {second_number} is: {result}")
            repeat = input("Do you want to perform another calculation with the current number? (y/n)"
                           "or start a new calculation?(ok): ").lower()
            if repeat == "ok":
                print("\n" * 20)
                print(art.logo)
                calculator()
            elif repeat == "y":
                first_number = result
                print("\n" * 20)
                print(art.logo)
                print("Current number: ", first_number)
            elif repeat == "n":
                print("Goodbye!")
                return
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        except KeyError:
            print("Invalid operation. Please enter a valid operation (+, -, *, /).")
        except ZeroDivisionError:
            print("Cannot divide by zero.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

calculator()



