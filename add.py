def add(a: float, b: float) -> float:
    return a + b

if __name__ == "__main__":
    try:
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))
        print(f"Sum: {add(x, y)}")
    except ValueError:
        print("Please enter valid numbers.")
