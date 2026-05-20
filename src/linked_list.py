from node import Node

class LinkedList:
    """A singly linked list implementation for inventory items."""

    def __init__(self):
        """Create an empty inventory list and initialize the next item identifier."""
        self.head = None
        self.next_id = 1

    def add_in_head(self, item_name):
        """Insert a new item at the beginning of the list."""
        new_node = Node(self.next_id, item_name)
        self.next_id += 1
        new_node.next = self.head
        self.head = new_node

    def display_entire_list(self):
        """Print all inventory items in order from head to tail."""
        current = self.head
        if current is None:
            print("The inventory is empty.")
            return

        while current is not None:
            print(f"ID: {current.id} | Item: {current.name}")
            current = current.next

    def add_in_end(self, item_name):
        """Append a new item at the end of the list."""
        new_node = Node(self.next_id, item_name)
        self.next_id += 1

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def search_by_id(self, target_id):
        """Search for an inventory item by its ID.

        Args:
            target_id (int): The ID to search for.

        Returns:
            Node | None: The matching node when found, otherwise None.
        """
        current = self.head
        while current is not None:
            if current.id == target_id:
                print(f"ID: {current.id} | Item: {current.name}")
                return current
            current = current.next

        print("Item not found.")
        return None

    def sum_total_nodes(self):
        """Return the total number of inventory items."""
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count

    def delete_by_id(self, target_id):
        """Delete an inventory item by its ID."""
        if self.head is None:
            print("The inventory is empty. No items to delete.")
            return

        if self.head.id == target_id:
            self.head = self.head.next
            print(f"Item with ID {target_id} has been deleted successfully.")
            return

        current = self.head
        previous = None
        while current is not None and current.id != target_id:
            previous = current
            current = current.next

        if current is None:
            print(f"Item with ID {target_id} not found.")
            return

        previous.next = current.next
        print(f"Item with ID {target_id} has been deleted successfully.")
