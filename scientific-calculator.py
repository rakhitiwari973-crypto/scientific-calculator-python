import math

def scientific_calculator():
    print("===== SCIENTIFIC CALCULATOR =====")

    while True:
        print("\nChoose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Square Root")
        print("6. Power")
        print("7. Sine")
        print("8. Cosine")
        print("9. Tangent")
        print("10. Logarithm")
        print("11. Factorial")
        print("12. Exit")

        choice = input("\nEnter your choice: ")

        try:
            if choice == '1':
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                print("Result:", a + b)

            elif choice == '2':
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                print("Result:", a - b)

            elif choice == '3':
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                print("Result:", a * b)

            elif choice == '4':
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                if b == 0:
                    print("Cannot divide by zero!")
                else:
                    print("Result:", a / b)

            elif choice == '5':
                a = float(input("Enter number: "))
                if a < 0:
                    print("Square root of a negative number is not defined!")
                else:
                    print("Result:", math.sqrt(a))

            elif choice == '6':
                a = float(input("Enter base: "))
                b = float(input("Enter power: "))
                print("Result:", math.pow(a, b))

            elif choice == '7':
                a = float(input("Enter angle in degrees: "))
                print("Result:", math.sin(math.radians(a)))

            elif choice == '8':
                a = float(input("Enter angle in degrees: "))
                print("Result:", math.cos(math.radians(a)))

            elif choice == '9':
                a = float(input("Enter angle in degrees: "))
                if a % 180 == 90:
                    print("Tangent is undefined!")
                else:
                    print("Result:", math.tan(math.radians(a)))

            elif choice == '10':
                a = float(input("Enter number: "))
                if a <= 0:
                    print("Logarithm is defined only for positive numbers!")
                else:
                    print("Result:", math.log10(a))

            elif choice == '11':
                a = int(input("Enter a non-negative integer: "))
                if a < 0:
                    print("Factorial is not defined for negative numbers.")
                else:
                    print("Result:", math.factorial(a))

            elif choice == '12':
                print("Thank you for using the calculator!")
                break

            else:
                print("Invalid choice! Try again.")

        except ValueError:
            print("Please enter a valid number.")

        except OverflowError:
            print("Number too large!")

scientific_calculator()
