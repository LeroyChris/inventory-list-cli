class Node:
    """Represents a single node in a singly linked list."""

    def __init__(self, item_id, item_name):
        """Initialize a node with a unique identifier and item name.

        Args:
            item_id (int): Unique identifier for the inventory item.
            item_name (str): Name of the inventory item.
        """
        self.id = item_id
        self.name = item_name
        self.next = None
