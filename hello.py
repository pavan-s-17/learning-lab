def calculate(first_number, second_number, operation):
    if operation == "+":
        return first_number + second_number
    if operation == "-":
        return first_number - second_number
    if operation == "*":
        return first_number * second_number
    if operation == "/":
        if second_number == 0:
            raise ValueError("Cannot divide by zero.")
        return first_number / second_number

    raise ValueError("Choose one of these operations: +, -, *, /")


def main():
    print("Simple Calculator")

    try:
        first_number = float(input("Enter first number: "))
        operation = input("Enter operation (+, -, *, /): ").strip()
        second_number = float(input("Enter second number: "))

        result = calculate(first_number, second_number, operation)
        print(f"Result: {result}")
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
