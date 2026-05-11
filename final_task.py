from abc import ABC, abstractmethod

class Product(ABC):
    def __init__(self, product_id, name, price, stock):
        self.__product_id = product_id
        self.__name = name
        self.price = price
        self.stock = stock

    @property
    def product_id(self):
        return self.__product_id

    @property
    def name(self):
        return self.__name

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self.__price = value

    @property
    def stock(self):
        return self.__stock

    @stock.setter
    def stock(self, value):
        if value < 0:
            raise ValueError("Stock cannot be negative.")
        self.__stock = value

    def reduce_stock(self, quantity):
        if quantity <= self.__stock:
            self.__stock -= quantity
        else:
            raise ValueError("Not enough stock!")

    @abstractmethod
    def apply_discount(self):
        pass

    @abstractmethod
    def display_info(self):
        pass


class PhysicalProduct(Product):
    def __init__(self, product_id, name, price, stock, weight):
        super().__init__(product_id, name, price, stock)
        self.weight = weight

    def apply_discount(self):
        shipping_fee = self.weight * 50
        return (self.price * 0.90) + shipping_fee

    def display_info(self):
        return f"[Physical] ID:{self.product_id:02d} | {self.name:<20} | Price: ${self.price:>7.2f} | Weight: {self.weight}kg"


class DigitalProduct(Product):
    def __init__(self, product_id, name, price, stock, download_link):
        super().__init__(product_id, name, price, stock)
        self.download_link = download_link

    def apply_discount(self):
        return self.price * 0.80

    def display_info(self):
        return f"[Digital]  ID:{self.product_id:02d} | {self.name:<20} | Price: ${self.price:>7.2f} | Link: {self.download_link}"


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, product):
        if product.stock > 0:
            self.items.append(product)
            product.reduce_stock(1)
            print(f"✅ '{product.name}' added to cart.")
        else:
            print(f"❌ Sorry, '{product.name}' is out of stock!")

    def view_cart(self):
        if not self.items:
            print("\nYour cart is currently empty.")
            return
        print("\n--- Current Cart Contents ---")
        for idx, item in enumerate(self.items, 1):
            print(f"{idx}. {item.name:<20} - ${item.price:.2f}")

    def checkout(self):
        if not self.items:
            print("\nNothing to checkout!")
            return
        
        total = 0
        print("\n" + "="*40)
        print("      CHECKOUT SUMMARY")
        print("="*40)
        for item in self.items:
            final_item_price = item.apply_discount()
            print(f"- {item.name:<20}: Final Price: ${final_item_price:>8.2f}")
            total += final_item_price
        
        print("-" * 40)
        print(f"GRAND TOTAL: ${total:>23.2f}")
        print("="*40)
        self.items = []


def main():
    inventory = [
        PhysicalProduct(1, "Gaming Laptop", 1200, 5, 2.5),
        PhysicalProduct(2, "Mechanical Keyboard", 100, 10, 1.2),
        DigitalProduct(3, "Lord of Mysteries Novel", 50, 50, "webnovel.com"),
        DigitalProduct(4, "Premium E-Book", 15, 100, "edu.com/book-pdf"),
        PhysicalProduct(5, "Wireless Mouse", 40, 20, 0.3),
        DigitalProduct(6, "Python Programming E-Book", 25, 200, "ebooks.com/python")
    ]
    
    cart = ShoppingCart()

    while True:
        print("\n--- 🛒 Smart E-Commerce System ---")
        print("[1] View All Products")
        print("[2] Add Product to Cart")
        print("[3] View Shopping Cart")
        print("[4] Search for a Product")
        print("[5] Checkout & Final Bill")
        print("[6] Exit")
        
        choice = input("\nSelect an option: ").strip()

        if choice == '1':
            print("\n--- Store Inventory ---")
            for p in inventory:
                print(p.display_info())

        elif choice == '2':
            try:
                p_id_input = input("Enter Product ID to add: ").strip()
                if not p_id_input: raise ValueError
                p_id = int(p_id_input)
                
                product = next((p for p in inventory if p.product_id == p_id), None)
                if product:
                    cart.add_item(product)
                else:
                    print("❌ Product ID not found.")
            except ValueError:
                print("⚠️ Error: Please enter a valid numeric ID.")

        elif choice == '3':
            cart.view_cart()

        elif choice == '4':
            query = input("Enter product name to search: ").strip().lower()
            if not query:
                print("⚠️ Please enter a search term.")
                continue
            results = [p for p in inventory if query in p.name.lower()]
            if results:
                print("\n--- Search Results ---")
                for r in results:
                    print(r.display_info())
            else:
                print("❌ No matching products found.")

        elif choice == '5':
            cart.checkout()

        elif choice == '6':
            print(f"Thank you for using our system. Goodbye Ahmed!")
            break
        
        else:
            print("⚠️ Invalid choice. Please select 1-6.")

if __name__ == "__main__":
    main()
    