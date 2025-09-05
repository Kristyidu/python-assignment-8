"""
TASK: Create a ShoppingCart class.

Requirements:
1. Store cart items in a dictionary (item → quantity).
2. Provide a method to add items.
3. Provide a method to remove items.
4. Provide a method to clear the cart.
5. Provide a method to calculate total price (with price list).

Example Usage:
    prices = {"Shirt": 5000, "Shoes": 12000}
    cart = ShoppingCart(prices)
    cart.add_item("Shirt", 2)
    print(cart.calculate_total())  # 10000
    cart.remove_item("Shirt", 1)
    print(cart.calculate_total())  # 5000
"""
class ShoppingCart:
    def __init__(self, price_list):
        self.price_list = price_list  
        self.items = {}               
    def add_item(self, item, quantity):
        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return
        
        if item in self.price_list:
            if item in self.items:
                self.items[item] += quantity  
            else:
                self.items[item] = quantity   
            print(f"Added {quantity} {item}(s) to cart.")
        else:
            print(f"Error: {item} is not available in the store.")

    def remove_item(self, item, quantity):
        if item not in self.items:
            print(f"{item} is not in the cart.")
            return
        
        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return

        if quantity >= self.items[item]:
            del self.items[item]
            print(f"Removed all {item}(s) from cart.")
        else:
            self.items[item] -= quantity
            print(f"Removed {quantity} {item}(s) from cart.")

    def calculate_total(self):
        total = 0
        for item, quantity in self.items.items():
            total += self.price_list[item] * quantity
        return total

    def clear_cart(self):
        self.items.clear()
        print("Cart has been cleared.")

prices = {"Shirt": 5000, "Shoes": 12000}
cart = ShoppingCart(prices)

cart.add_item("Shirt", 2)
print(cart.calculate_total())  

cart.remove_item("Shirt", 1)
print(cart.calculate_total())  
