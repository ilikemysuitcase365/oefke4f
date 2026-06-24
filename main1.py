def binary_to_decimal():
    binary_str = input("Enter your Binary: ")
    try:
        decimal_val = int(binary_str, 2)
        print(f"Decimal : {decimal_val}")
    except ValueError:
        print("Invalid input! Please enter only 0s and 1s.")
binary_to_decimal()