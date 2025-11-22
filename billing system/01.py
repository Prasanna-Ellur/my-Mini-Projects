class Quick:
    def __init__(self, product_name, price, quantity):
        self.product_name = product_name
        self.price = price
        self.quantity = quantity
        self.total_price = self.price * self.quantity

    def calc_total_price(self):
        self.total_price = self.price * self.quantity
        print(f"{self.total_price}")

    def show(self):
        print(f"Your item is {self.product_name}\nYour total price = {self.total_price}")

class Electronics(Quick):
    def __init__(self, product_name, price, quantity, warranty=5):
        super().__init__(product_name, price, quantity)
        self.warranty = warranty

    def show(self):
        super().show()
        print(f"Warranty is about {self.warranty} yrs")

class Clothing(Electronics):
    def __init__(self, product_name, price, quantity, warranty=5, size=None):
        super().__init__(product_name, price, quantity, warranty)
        self.size = size

    def set_size(self, size=None):
        sizes = ("S", "M", "L", "XL")
        if size is None:
            size = input("Enter the size required: ").upper()
        else:
            size = size.upper()
        if size in sizes:
            print("Size is available")
            self.size = size
        else:
            print("Size not available")
            self.size = None

    def show(self):
        super().show()
        print(f"Size: {self.size}")

class Cart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(f"Added: {product.product_name}")

    def remove_product(self, product_name):
        for product in self.products:
            if product.product_name == product_name:
                self.products.remove(product)
                print(f"Removed: {product_name}")
                return
        print("Product not available")

    def total(self):
        return sum(p.total_price for p in self.products)

    def calc_discount(self, discount_percent):
        total_price = self.total()
        discount_amount = total_price * discount_percent / 100
        final_price = total_price - discount_amount
        print(f"Price after {discount_percent}% discount: {final_price}")
        return final_price

    def show_cart(self):
        for product in self.products:
            product.show()
        print(f"Total price of all products: {self.total()}")
        print(f"Discounted price: {self.calc_discount(10)}")

    def checkout(self):
        print("Proceeding to checkout...")
        self.show_cart()
        print("Thank you for your purchase!")

    def __gt__(self, other):
        if isinstance(other, Cart):
            return len(self.products) > len(other.products)
        return NotImplemented

# ==== Demo: Final Step ====

# Create products
quick_item = Quick("Notebook", 50, 2)
electronics_item = Electronics("Headphones", 2000, 1)
clothing_item = Clothing("T-shirt", 300, 2)
clothing_item.set_size("M")  # Set size programmatically

# Create cart and add products
my_cart = Cart()
my_cart.add_product(quick_item)
my_cart.add_product(electronics_item)
my_cart.add_product(clothing_item)

# Show cart and checkout
my_cart.checkout()

# Compare with another cart (optional)
another_cart = Cart()
another_cart.add_product(Quick("Pen", 10, 5))

print("\nWhich cart has more items?")
if my_cart > another_cart:
    print("My cart has more items.")
else:
    print("Another cart has more or equal items.")
