# Singly Linked List Inventory Report

**Name:** Leroy Christopher Gerson  
**Student ID:** 25110500025  
**Project Title:** CLI-Based Inventory List

## Project Overview
This project implements a simple inventory management system using a singly linked list. The application is designed as a command line interface (CLI) and separates responsibilities into three source files:

- `node.py` — defines the linked list node structure
- `linked_list.py` — implements linked list operations and inventory management logic
- `main.py` — provides the user interface and command handling

## Program Behavior
The CLI allows the user to:

1. Add a new item at the head of the list
2. Add a new item at the end of the list
3. Delete an item by its ID
4. Search for an item by its ID
5. Display the complete inventory list
6. Show the total number of inventory items
7. Exit the program

## Example Output
========================================
         INVENTORY SYSTEM CLI           
========================================
  [1] Add item at head
  [2] Add item at end
  [3] Delete item by ID
  [4] Search item by ID
  [5] Display entire list
  [6] Show total items
  [0] Exit
========================================
Enter your choice: 1
----------------------------------------
Enter item name: Book
Item added at head successfully.

... (subsequent interactions continue as expected)

## Complexity Analysis

1. Adding an item at the head (`add_in_head`)
   - Complexity: O(1)
   - Explanation: This operation only changes the head pointer to the new node.

2. Adding an item at the end (`add_in_end`)
   - Complexity: O(N)
   - Explanation: The method traverses the list to reach the tail before appending the new node.

3. Deleting an item by ID (`delete_by_id`)
   - Complexity: O(1) best case, O(N) worst case
   - Explanation: If the item is at the head, deletion is constant time; otherwise, it requires scanning the list.

4. Searching for an item by ID (`search_by_id`)
   - Complexity: O(N)
   - Explanation: The method traverses nodes until it finds a matching ID or reaches the end.

5. Displaying the entire list (`display_entire_list`)
   - Complexity: O(N)
   - Explanation: All nodes are visited and printed in order.

6. Counting total items (`sum_total_nodes`)
   - Complexity: O(N)
   - Explanation: The method iterates through every node to count them.
