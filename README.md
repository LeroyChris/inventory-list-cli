# Inventory List CLI

A simple command line inventory management system built using a singly linked list in Python.

## Project Structure

- `src/node.py` — defines the `Node` data structure for each inventory item
- `src/linked_list.py` — implements the singly linked list and inventory operations
- `src/main.py` — provides the command line interface and user interaction
- `laporan.md` — project report and complexity analysis

## Features

- Add an item at the head of the inventory list
- Add an item at the end of the inventory list
- Delete an item by ID
- Search for an item by ID
- Display all inventory items
- Show the total item count

## Requirements

- Python 3.7 or later

## Installation & Usage

1. Open a terminal in the project root directory.
2. Run the CLI application:

```bash
python src/main.py
```

3. Follow the menu options to add, delete, search, display, or count inventory items.

## Notes

- Each item is assigned a unique numeric ID automatically.
- The inventory is stored in memory only; data is not persisted between runs.
- Invalid numeric input is handled gracefully when searching or deleting by ID.

## License

This project is available for educational use.