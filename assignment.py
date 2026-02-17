print("PERIMETER OF SHAPES")
print("Select a shape to calculate the perimeter:")
print("1. Square")
print("2. Rectangle")
print("3. Circle")
print("4. Triangle")
print("5. Parallelogram")

# Request Information from the user
choice = int(input("Enter your choice(1-5): "))
if choice == 1:
    print("\n== Square ==")
    L = float(input("Enter your Length: "))
    perimeter = 4 * L
    print(f"Perimeter of Square = {perimeter}")

elif choice == 2:
    print("\n-- Rectangle  ---")
    L = float(input("Enter your Length: "))
    B = float(input("Enter your Braedth: "))
    perimeter = 2 * (L + B)
    print(f"Perimeter of Rectangle = {perimeter}")

elif choice == 3:
    print("\n--- Cirlce ---")
    r = float(input("Enter your radius: "))
    perimeter = 2 * 3.142 * r
    print(f"Perimeter of Circle = {perimeter}")

elif choice == 4:
    print("\n--- Triangle ---")
    a = float(input("Enter a: "))
    b = float(input("Enter b: "))
    c = float(input("Enter c: "))
    perimeter = a + b + c
    print(f"Perimeter of Triangle = {perimeter}")

elif choice == 5:
    print("\n--- Parallelogram ---")
    base = float(input("Enter your base: "))
    side = float(input("Enter your side: "))
    perimeter = 2 * (base + side)
    print(f"Perimeter of Parallelogram = {perimeter}")