products = []

def collect_product():
    print("\n --- Add New Product ---")
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter product quantity: "))
    product = {"name": name, "price": price, "quantity": quantity}
    products.append(product)
    print(f"Product added: {product['name']}")