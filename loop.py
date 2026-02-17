
# Shopping Cart
# Procedural Approach
cart_items = []

def add_item(name, price, quantity):
    cart_items.append({
        "name" : name,
        "price" : price,
        "quantity" : quantity
    })


def remove_item(name):
    for item in cart_items:
        if item['name'] == name:
            cart_items.remove(item)
            return True
    return False

def calculate_total():
    total = 0
    for item in cart_items:
        total += item["price"] * item["quantity"]
    return total

def display_cart():
    print("Shopping cart: ")
    for item in cart_items:
        print(f"{item['name']} - ${item['price']} * {item['quantity']}")
    print(f"Total: ${calculate_total()}")

add_item("Iphone", 1539.60, 5.8)
add_item("Bread", 17, 2.8)


# OOP Approach
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    
    def __str__(self):
        return f"{self.name} (${self.price})"

class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
    
    def get_subtotal(self):
        return self.product.price * self.quantity
    
    def __str__(self):
        return f"{self.product.name} - ${self.product.price} * {self.quantity} = ${self.get_subtotal():.2f}"

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, product, quantity=1):
        for item in self.items:
            if item.product.name == product.name:
                item.quantity  == quantity
                print(f"Updated {product.name} quantity to {item.quantity}")

                return

        cart_item = CartItem(product, quantity)
        self.items.append(cart_item)    
        print(f"Added {quantity} * {product.name} to cart")


    def remove_item(self, product_name):
        for item in self.items:
            if item.product.name == product_name:
                self.items.remove(item)
                print(f"Removed {product_name} from cart")

                return True
        print(f"{product_name} not found in cart")
        return False

    def update_quantity(self, product_name, new_quantity):
        for item in self.items:
            if item.product.name == product_name:
                item.quantity = new_quantity
                print(f"Updated {product_name} quantity to {new_quantity}")

                return True
        return False


    def get_total(self):
        return sum(item.get_subtotal() for item in self.items)

    def display_cart(self):
        if not self.items:
            print("cart is empty")
            return

        print("\n==== Shopping Cart ====")
        for item in self.items:
            print(f"{item}")
        print(f"{'=' * 25}")

        print(f"Total: ${self.get_total():.2f\n}")


    def clear_cart(self):
        self.items = []

        print("Cart cleared")

cart = ShoppingCart

apple = Product("Apple", 1.80)
bread = Product("Bread", 2.50)
milk = Product("Milk", 8.9)

cart.add_item(apple, 5)
cart.add_item(bread, 7)
cart.add_item(milk, 9)
cart.display_cart()

cart.add_item(apple, 3)
cart.display_cart()

cart.remove_item("Bread")
cart.display_cart()