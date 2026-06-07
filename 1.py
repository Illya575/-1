def find_product(products, target):
    for i in range(len(products)):
        if products[i] == target:
            return i + 1
    print("Product not found")
    return -1


products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"]

print("Product list:", products)

target = input("Enter product name: ")

result = find_product(products, target)

if result != -1:
    print(f"Product found at position {result}")
