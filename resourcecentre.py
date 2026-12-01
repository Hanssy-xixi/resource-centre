# Add comment for code review practice

# Member discount: 10% discount applies for registered members
# ============================================================
# Resource Centre System (Refactored Version)
# Improvements: meaningful names, remove duplicate code, split functions, remove dead code
# ============================================================

# Constants
AVAILABLE = "Yes"
LOANED = "No"

MENU_MIN = 0
MENU_MAX = 4
TYPE_CAMERA = 1
TYPE_LAPTOP = 2


def print_header(message):
    print("")
    print("==============================================")
    print(message)
    print("==============================================")


# Data storage: rename from c / l to meaningful names
camera_list = [
    ["C001", "Nikon COOLPIX L32", AVAILABLE, ""],
    ["C002", "Canon PowerShot A4000 IS", AVAILABLE, ""],
    ["C003", "Olympus TG-6 Tough", AVAILABLE, ""],
]
laptop_list = [
    ["L001", "Lenovo Yoga Pro 7", AVAILABLE, ""],
    ["L002", "ASUS Vivobook", AVAILABLE, ""],
    ["L003", "HP Pavilion Plus 14", AVAILABLE, ""],
]


def show_menu():
    """Display menu and get user menu choice"""
    user_choice = -1
    while not MENU_MIN <= user_choice <= MENU_MAX:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("0. Quit")
        menu_input = input("Enter your choice >")
        # simple input safe check
        if menu_input.isdigit():
            user_choice = int(menu_input)
        if not MENU_MIN <= user_choice <= MENU_MAX:
            print("Invalid choice, please enter again.\n")
    return user_choice


def add_item(item_list, item_type_name):
    """Generic function: add camera or laptop (remove duplicate code)"""
    asset_tag = input("Enter asset tag >")
    description = input("Enter description >")
    item_list.append([asset_tag, description, AVAILABLE, ""])
    print(f"{item_type_name} added.")


def display_available_items(item_list):
    """Print only available items from a list"""
    for item in item_list:
        if item[2] == AVAILABLE:
            print(item[0], item[1])


def loan_item(item_list, item_type_name):
    """Generic function: loan out an item"""
    print("\nAvailable items:")
    display_available_items(item_list)
    asset_tag = input("Enter asset tag >")
    due_date = input("Enter due date >")

    for item in item_list:
        if item[0] == asset_tag:
            if item[2] == AVAILABLE:
                item[2] = LOANED
                item[3] = due_date
                print(f"{item_type_name} {asset_tag} loaned out.")
            else:
                print(f"Sorry, {asset_tag} is already loaned out.")
            return
    print("Item tag not found.")


def return_item(item_list, item_type_name):
    """Generic function: return an item"""
    asset_tag = input("Enter asset tag >")
    for item in item_list:
        if item[0] == asset_tag:
            item[2] = AVAILABLE
            item[3] = ""
            print(f"{item_type_name} {asset_tag} returned.")
            return
    print("Item tag not found.")


def run_system():
    """Main program flow (split from huge go() function)"""
    user_choice = show_menu()
    while user_choice != 0:
        if user_choice == 1:
            print_header("Add an item")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            type_option = int(input("Enter option to select item type >"))
            if type_option == TYPE_CAMERA:
                add_item(camera_list, "Digital camera")
            elif type_option == TYPE_LAPTOP:
                add_item(laptop_list, "Laptop")
            else:
                print("Invalid item type.")

        elif user_choice == 2:
            print_header("Display available items")
            print("-- Cameras --")
            display_available_items(camera_list)
            print("-- Laptops --")
            display_available_items(laptop_list)

        elif user_choice == 3:
            print_header("Loan an item")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            type_option = int(input("Enter option to select item type >"))
            if type_option == TYPE_CAMERA:
                loan_item(camera_list, "Camera")
            elif type_option == TYPE_LAPTOP:
                loan_item(laptop_list, "Laptop")
            else:
                print("Invalid item type.")

        elif user_choice == 4:
            print_header("Return an item")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            type_option = int(input("Enter option to select item type >"))
            if type_option == TYPE_CAMERA:
                return_item(camera_list, "Camera")
            elif type_option == TYPE_LAPTOP:
                return_item(laptop_list, "Laptop")
            else:
                print("Invalid item type.")

        else:
            print("Invalid choice.")

        user_choice = show_menu()

    print("Good bye.")


# start program
run_system()
