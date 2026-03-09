"""
inventory.py

This program reads shoe data from inventory.txt
and allows the user to manage the shoe inventory.

Main features:
- Read shoe data from a text file
- Capture a new shoe
- View all shoes
- Re-stock the shoe with the lowest quantity
- Search for a shoe by code
- Calculate the value per item
- Show the shoe with the highest quantity as being for sale
"""

# Global list used to store all Shoe objects
shoes_list = []


class Shoe:
    """
    A class used to represent a shoe in the inventory.
    """

    def __init__(self, country, code, product, cost, quantity):
        """
        Initialise a Shoe object with country, code, product, cost and quantity.
        """
        self.country = country
        self.code = code
        self.product = product
        self.cost = float(cost)
        self.quantity = int(quantity)

    def get_cost(self):
        """
        Return the cost of the shoe.
        """
        return self.cost

    def get_quantity(self):
        """
        Return the quantity of the shoe.
        """
        return self.quantity

    def __str__(self):
        """
        Return a readable string representation of a Shoe object.
        """
        return (
            f"Country : {self.country}\n"
            f"Code    : {self.code}\n"
            f"Product : {self.product}\n"
            f"Cost    : {self.cost:.2f}\n"
            f"Quantity: {self.quantity}"
        )


def read_shoes_data():
    """
    Read shoe data from inventory.txt, create Shoe objects,
    and store them in shoes_list.

    The first line of the file is skipped because it contains headers.
    """
    shoes_list.clear()

    try:
        with open("inventory.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()

        for line_number, line in enumerate(lines[1:], start=2):
            parts = line.strip().split(",")

            if len(parts) != 5:
                print(f"Skipping invalid row on line {line_number}: {line.strip()}")
                continue

            country, code, product, cost, quantity = parts

            try:
                shoe = Shoe(country, code, product, cost, quantity)
                shoes_list.append(shoe)
            except ValueError:
                print(f"Skipping row with invalid numeric data on line {line_number}: {line.strip()}")

        print(f"\nShoe data loaded successfully. {len(shoes_list)} shoes found.\n")

    except FileNotFoundError:
        print("\nError: inventory.txt was not found.")
        print("Make sure inventory.txt is in the same folder as inventory.py.\n")

    except Exception as error:
        print(f"\nAn unexpected error occurred while reading the file: {error}\n")


def capture_shoes():
    """
    Ask the user for shoe details, create a Shoe object,
    add it to shoes_list, and append it to inventory.txt.
    """
    print("\nEnter details for the new shoe:")

    country = input("Country: ").strip()
    code = input("Code: ").strip()
    product = input("Product: ").strip()

    # Check for duplicate shoe code
    for shoe in shoes_list:
        if shoe.code.lower() == code.lower():
            print("\nA shoe with that code already exists. Please use a unique code.\n")
            return

    while True:
        try:
            cost = float(input("Cost: ").strip())
            if cost < 0:
                print("Cost cannot be negative.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number for cost.")

    while True:
        try:
            quantity = int(input("Quantity: ").strip())
            if quantity < 0:
                print("Quantity cannot be negative.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number for quantity.")

    new_shoe = Shoe(country, code, product, cost, quantity)
    shoes_list.append(new_shoe)

    try:
        with open("inventory.txt", "a", encoding="utf-8") as file:
            file.write(f"\n{country},{code},{product},{cost},{quantity}")
        print("\nNew shoe captured and saved successfully.\n")
    except Exception as error:
        print(f"\nThe shoe was added to memory, but the file could not be updated: {error}\n")


def view_all():
    """
    Display all shoes in shoes_list in a readable format.
    """
    if not shoes_list:
        print("\nNo shoes available to display. Load the data first.\n")
        return

    print("\n" + "=" * 50)
    print("ALL SHOES")
    print("=" * 50)

    for index, shoe in enumerate(shoes_list, start=1):
        print(f"\nShoe {index}")
        print("-" * 50)
        print(shoe)

    print("\n")


def update_inventory_file():
    """
    Rewrite inventory.txt using the current contents of shoes_list.
    This is useful after updating stock quantities.
    """
    try:
        with open("inventory.txt", "w", encoding="utf-8") as file:
            file.write("Country,Code,Product,Cost,Quantity\n")
            for shoe in shoes_list:
                file.write(
                    f"{shoe.country},{shoe.code},{shoe.product},{shoe.cost},{shoe.quantity}\n"
                )
    except Exception as error:
        print(f"\nError while updating inventory.txt: {error}\n")


def re_stock():
    """
    Find the shoe with the lowest quantity and ask the user if they want
    to add more stock. If yes, update both shoes_list and inventory.txt.
    """
    if not shoes_list:
        print("\nNo shoes available. Load the data first.\n")
        return

    lowest_shoe = shoes_list[0]

    for shoe in shoes_list:
        if shoe.quantity < lowest_shoe.quantity:
            lowest_shoe = shoe

    print("\nShoe with the lowest quantity:")
    print("-" * 50)
    print(lowest_shoe)

    choice = input("\nWould you like to restock this shoe? (yes/no): ").strip().lower()

    if choice == "yes":
        while True:
            try:
                add_amount = int(input("How many shoes would you like to add? ").strip())
                if add_amount < 0:
                    print("Please enter a positive whole number.")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter a whole number.")

        lowest_shoe.quantity += add_amount
        update_inventory_file()

        print("\nStock updated successfully.")
        print("Updated shoe details:")
        print("-" * 50)
        print(lowest_shoe)
        print()

    else:
        print("\nRestock cancelled.\n")


def search_shoe():
    """
    Search for a shoe using its code and print the matching shoe.
    """
    if not shoes_list:
        print("\nNo shoes available. Load the data first.\n")
        return None

    search_code = input("\nEnter the shoe code to search for: ").strip()

    for shoe in shoes_list:
        if shoe.code.lower() == search_code.lower():
            print("\nShoe found:")
            print("-" * 50)
            print(shoe)
            print()
            return shoe

    print("\nNo shoe found with that code.\n")
    return None


def value_per_item():
    """
    Calculate and display the total value for each shoe.
    Formula: value = cost * quantity
    """
    if not shoes_list:
        print("\nNo shoes available. Load the data first.\n")
        return

    print("\n" + "=" * 70)
    print("VALUE PER ITEM")
    print("=" * 70)

    for shoe in shoes_list:
        total_value = shoe.get_cost() * shoe.get_quantity()
        print(
            f"Product: {shoe.product:<20} "
            f"Code: {shoe.code:<10} "
            f"Value: {total_value:.2f}"
        )

    print()


def highest_qty():
    """
    Find the shoe with the highest quantity and print it as being for sale.
    """
    if not shoes_list:
        print("\nNo shoes available. Load the data first.\n")
        return

    highest_shoe = shoes_list[0]

    for shoe in shoes_list:
        if shoe.quantity > highest_shoe.quantity:
            highest_shoe = shoe

    print("\n" + "=" * 50)
    print("SHOE FOR SALE")
    print("=" * 50)
    print(highest_shoe)
    print("\nThis shoe has the highest quantity and is now for sale.\n")


def menu():
    """
    Display the main menu and execute the user's selected option.
    """
    while True:
        print("=" * 45)
        print("SHOE INVENTORY MENU")
        print("=" * 45)
        print("1. Read shoe data from file")
        print("2. Capture a new shoe")
        print("3. View all shoes")
        print("4. Re-stock lowest quantity shoe")
        print("5. Search for a shoe by code")
        print("6. Calculate value per item")
        print("7. Show shoe with highest quantity")
        print("8. Exit")
        print("=" * 45)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            read_shoes_data()
        elif choice == "2":
            capture_shoes()
        elif choice == "3":
            view_all()
        elif choice == "4":
            re_stock()
        elif choice == "5":
            search_shoe()
        elif choice == "6":
            value_per_item()
        elif choice == "7":
            highest_qty()
        elif choice == "8":
            print("\nGoodbye!\n")
            break
        else:
            print("\nInvalid choice. Please select a number from 1 to 8.\n")


# Start the program
menu()