from linked_list import LinkedList


def main():
    """Run the inventory management command line interface."""
    inventory_list = LinkedList()

    while True:
        print("========================================")
        print("         INVENTORY SYSTEM CLI           ")
        print("========================================")
        print("  [1] Add item at head")
        print("  [2] Add item at end")
        print("  [3] Delete item by ID")
        print("  [4] Search item by ID")
        print("  [5] Display entire list")
        print("  [6] Show total items")
        print("  [0] Exit")
        print("========================================")

        choice = input("Enter your choice: ")
        print("-" * 40)

        if choice == '1':
            item_name = input("Enter item name: ")
            inventory_list.add_in_head(item_name)
            print("Item added at head successfully.")

        elif choice == '2':
            item_name = input("Enter item name: ")
            inventory_list.add_in_end(item_name)
            print("Item added at end successfully.")

        elif choice == '3':
            try:
                item_id = int(input("Enter item ID to delete: "))
            except ValueError:
                print("Invalid ID. Please enter a numeric value.")
                continue
            inventory_list.delete_by_id(item_id)

        elif choice == '4':
            try:
                item_id = int(input("Enter item ID to search: "))
            except ValueError:
                print("Invalid ID. Please enter a numeric value.")
                continue
            inventory_list.search_by_id(item_id)

        elif choice == '5':
            print("\n=== Inventory List ===")
            inventory_list.display_entire_list()

        elif choice == '6':
            total_items = inventory_list.sum_total_nodes()
            print(f"Total items in inventory: {total_items}")

        elif choice == '0':
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
