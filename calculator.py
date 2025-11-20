def addition(num1, num2):
    return num1 + num2

def subtraction(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def division(num1, num2):
    if num2 == 0:
        raise ValueError("Cannot divide by zero.")
    return num1 / num2

def remainder(num1, num2):
    if num2 == 0:
        raise ValueError("Cannot divide by zero.")
    return num1 % num2

def main():
    """Main function to run the calculator."""
    print("---- Simple Calculator ----")
    print("Operations: Add(+), Subtract(-), Multiply(*), Divide(/), Remainder(%)")
    print("Enter 'exit' at any time to close the calculator.\n")

    operations = {
        "+": addition,
        "-": subtraction,
        "*": multiply,
        "/": division,
        "%": remainder,
    }

    while True:
        try:
            num1_input = input("Enter the first number: ")
            if num1_input.lower() == 'exit':
                break
            num1 = float(num1_input)

            oprtr = input("Enter the operator (+, -, *, /, %): ")
            if oprtr.lower() == 'exit':
                break

            num2_input = input("Enter the second number: ")
            if num2_input.lower() == 'exit':
                break
            num2 = float(num2_input)

            if oprtr in operations:
                result = operations[oprtr](num1, num2)
                print(f"Result: {result}\n")
            else:
                print("Invalid operator! Please try again.\n")

        except ValueError as e:
            # Handles both float conversion errors and division by zero
            print(f"Error: {e}. Please try again.\n")
        except Exception as e:
            print(f"An unexpected error occurred: {e}. Please try again.\n")

    print("Calculator closed.")

if __name__ == "__main__":
    main()
