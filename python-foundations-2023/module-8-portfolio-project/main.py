# High-level pseudocode representation of the code:
# # Define the ItemToPurchase class with attributes (item_name, item_description, item_price, item_quantity)
# class ItemToPurchase:
#     method __init__(self, item_name, item_description, item_price, item_quantity)
#         Initialize item attributes with provided values
#
# # Define the ShoppingCart class with attributes (customer_name, current_date, cart_items)
# class ShoppingCart:
#     method __init__(self, customer_name, current_date)
#         Initialize shopping cart attributes with provided values
#         Create an empty list to store cart items
#
#     method add_item(self, item_to_purchase)
#         Append item_to_purchase to the cart_items list
#
#     method remove_item(self, item_name)
#         Iterate through cart_items
#             If item's name matches item_name
#                 Remove item from cart_items
#                 Return
#
#     method modify_item(self, item_to_purchase)
#         Iterate through cart_items
#             If item's name matches item_to_purchase's name
#                 Update item's description, price, and quantity if provided
#                 Return
#
#     method get_num_items_in_cart(self)
#         Initialize total_quantity to 0
#         Iterate through cart_items
#             Add item's quantity to total_quantity
#         Return total_quantity
#
#     method get_cost_of_cart(self)
#         Initialize total_cost to 0
#         Iterate through cart_items
#             Add item's price multiplied by item's quantity to total_cost
#         Return total_cost
#
#     method print_total(self)
#         If cart_items is empty
#             Print "SHOPPING CART IS EMPTY"
#             Return
#         Print customer_name's Shopping Cart - current_date
#         Print Number of Items: get_num_items_in_cart()
#         Iterate through cart_items
#             Print item's name @ item's price = item's price multiplied by item's quantity
#         Print Total: total_cost formatted as currency
#
#     method print_descriptions(self)
#         If cart_items is empty
#             Print "SHOPPING CART IS EMPTY"
#             Return
#         Print customer_name's Shopping Cart - current_date
#         Print Item Descriptions:
#         Iterate through cart_items
#             Print item's name: item's description
#
# # Define a function print_menu() to display menu options
# function print_menu()
#     Print MENU
#     Print "a - Add item to cart"
#     Print "r - Remove item from cart"
#     Print "m - Modify item in cart"
#     Print "i - Output items' descriptions"
#     Print "o - Output shopping cart"
#     Print "c - Change item quantity"
#     Print "q - Quit"
#
# # Define the main function
# function main()
#     Prompt user for customer's name and today's date
#     Create a ShoppingCart object with provided customer name and date
#
#     Repeat until user chooses to quit
#         Display the menu using print_menu()
#
#         Get user's choice
#
#         If choice is 'a':
#             Prompt user for item details (name, description, price, quantity)
#             Create an ItemToPurchase object with input details
#             Add item to shopping cart and display a confirmation message
#
#         If choice is 'r':
#             Prompt user to enter the name of the item to remove
#             Remove item from shopping cart and display a message if not found
#
#         If choice is 'm':
#             Prompt user to enter item details to modify (name, description, price, quantity)
#             Create an ItemToPurchase object with input details
#             Modify item in shopping cart and display a message if not found
#
#         If choice is 'i':
#             Display descriptions of items in shopping cart
#
#         If choice is 'o':
#             Display total cost and details of items in shopping cart
#
#         If choice is 'c':
#             Prompt user to enter item name and new quantity
#             Create an ItemToPurchase object with new quantity
#             Change item quantity in shopping cart
#
#         If choice is 'q':
#             Display "Exiting the program." and exit the loop
#
#         If choice is not valid:
#             Display "Invalid option. Please try again."
#
# # Call the main function when the script is run
# if __name__ == "__main__":
#     main()
#
class ItemToPurchase:
    """A class to represent an item to be purchased."""

    def __init__(self, item_name, item_description, item_price, item_quantity):
        """
        Initialize the ItemToPurchase with name, description, price, and quantity.

        :param item_name: Name of the item
        :param item_description: Description of the item
        :param item_price: Price of the item
        :param item_quantity: Quantity of the item
        """
        self.item_name = item_name
        self.item_description = item_description
        self.item_price = item_price
        self.item_quantity = item_quantity


class ShoppingCart:
    """A class to represent a shopping cart."""

    def __init__(self, customer_name, current_date):
        """
        Initialize the ShoppingCart with customer's name, current date, and an empty cart.

        :param customer_name: Name of the customer
        :param current_date: Current date
        """
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    def add_item(self, item_to_purchase):
        """Add an item to the shopping cart."""
        self.cart_items.append(item_to_purchase)

    def remove_item(self, item_name):
        """
        Remove an item from the shopping cart by its name.
        Prints a message if the item is not found.
        """
        item_found = False
        for item in self.cart_items:
            if item.item_name == item_name:
                self.cart_items.remove(item)
                item_found = True
                break
        if not item_found:
            print("Item not found in cart. Nothing removed.")

    def modify_item(self, item_to_purchase):
        """
        Modify an item in the shopping cart.
        Updates description, price, and quantity of the item if it is found.
        """
        item_found = False
        for item in self.cart_items:
            if item.item_name == item_to_purchase.item_name:
                item.item_description = item_to_purchase.item_description
                item.item_price = item_to_purchase.item_price
                item.item_quantity = item_to_purchase.item_quantity
                item_found = True
                break
        if not item_found:
            print("Item not found in cart. Nothing modified.")

    def get_num_items_in_cart(self):
        """Return the total quantity of all items in the cart."""
        return sum(item.item_quantity for item in self.cart_items)

    def get_cost_of_cart(self):
        """Calculate and return the total cost of the shopping cart."""
        return sum(item.item_price * item.item_quantity for item in self.cart_items)

    def print_total(self):
        """Print the total cost and details of each item in the shopping cart."""
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
            return
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print(f"Number of Items: {self.get_num_items_in_cart()}")
        total_cost = 0
        for item in self.cart_items:
            cost = item.item_price * item.item_quantity
            print(f"{item.item_name} @ {item.item_price} = {cost}")
            total_cost += cost
        print(f"Total: ${total_cost}")

    def print_descriptions(self):
        """Print descriptions of each item in the shopping cart."""
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
            return
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print("Item Descriptions:")
        for item in self.cart_items:
            print(f"{item.item_name}: {item.item_description}")


def print_menu():
    """Display the menu options for the shopping cart program."""
    print("MENU")
    print("a - Add item to cart")
    print("r - Remove item from cart")
    print("m - Modify item in cart")
    print("i - Output items' descriptions")
    print("o - Output shopping cart")
    print("c - Change item quantity")
    print("q - Quit")


def get_valid_input(prompt, expected_type):
    """
    Prompt user for input and ensure it is of the expected type.

    :param prompt: The prompt to display to the user
    :param expected_type: The expected data type of the user input
    :return: User input of the expected type
    """
    while True:
        try:
            return expected_type(input(prompt))
        except ValueError:
            print("Invalid input. Please try again.")


def main():
    """Main function to run the shopping cart program."""
    customer_name = input("Enter customer's name: ")
    current_date = input("Enter today's date: ")
    cart = ShoppingCart(customer_name, current_date)

    while True:
        print_menu()
        choice = input("Choose an option: ")

        if choice == 'a':
            # Add item workflow
            item_name = input("Enter the item name: ")
            item_description = input("Enter the item description: ")
            item_price = get_valid_input("Enter the item price: ", float)
            item_quantity = get_valid_input("Enter the item quantity: ", int)
            item = ItemToPurchase(item_name, item_description, item_price, item_quantity)
            cart.add_item(item)
            print("Item added.")

        elif choice == 'r':
            # Remove item workflow
            item_name = input("Enter item name to remove: ")
            cart.remove_item(item_name)

        elif choice == 'm':
            # Modify item workflow
            item_name = input("Enter the item name to modify: ")
            item_description = input("Enter the item description: ")
            item_price = get_valid_input("Enter the item price: ", float)
            item_quantity = get_valid_input("Enter the item quantity: ", int)
            item = ItemToPurchase(item_name, item_description, item_price, item_quantity)
            cart.modify_item(item)

        elif choice == 'i':
            # Output item descriptions
            cart.print_descriptions()

        elif choice == 'o':
            # Output shopping cart
            cart.print_total()

        elif choice == 'c':
            # Change item quantity workflow
            item_name = input("Enter item name: ")
            item_quantity = get_valid_input("Enter the new quantity: ", int)
            item = ItemToPurchase(item_name, "", 0, item_quantity)
            cart.modify_item(item)

        elif choice == 'q':
            # Quit the program
            print("Exiting the program.")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
