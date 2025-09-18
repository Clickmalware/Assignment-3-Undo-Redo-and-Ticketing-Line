# Import the Node class you created in node.py
from node import Node

# Implement your Stack class here
class Stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

#push(value): Adds a new Node with the provided value to the top of the stack
    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

#pop(): Removes the Node at the top of the stack and returns the value.
    def pop(self):
        if self.is_empty():
            return None
        popped_value = self.top.value
        self.top = self.top.next
        return popped_value

#peek(): Returns the value of the Node on the top without removing it.
    def peek(self):
        if self.is_empty():
            return None
        return self.top.value

#print_stack(): Prints out the current stack contents.
    def print_stack(self):
        current = self.top
        stack_values = []
        while current:
            stack_values.append(current.value)
            current = current.next
        print(" -> ".join(stack_values) if stack_values else "Stack is empty")

def run_undo_redo():
    # Create instances of the Stack class for undo and redo
    undo_stack = Stack()
    redo_stack = Stack()

    while True:
        print("\n--- Undo/Redo Manager ---")
        print("1. Perform action")
        print("2. Undo")
        print("3. Redo")
        print("4. View Undo Stack")
        print("5. View Redo Stack")
        print("6. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            action = input("Describe the action (e.g., Insert 'a'): ")
            undo_stack.push(action)
            redo_stack = Stack()  # Clear the redo stack on new action
            print(f"Action performed: {action}")

        elif choice == "2":
            # Pop an action from the undo stack and push it onto the redo stack
            if undo_stack.is_empty():
                print("No actions to undo.")
            else:
                action = undo_stack.pop()
                redo_stack.push(action)
                print(f"Action undone: {action}")   

        elif choice == "3":
            # Pop an action from the redo stack and push it onto the undo stack
            if redo_stack.is_empty():
                print("No actions to redo.")
            else:
                action = redo_stack.pop()
                undo_stack.push(action)
                print(f"Action redone: {action}")   

        elif choice == "4":
            # Print the undo stack
            print("\nUndo Stack:")
            undo_stack.print_stack()

        elif choice == "5":
            # Print the redo stack
            print("\nRedo Stack:")
            redo_stack.print_stack()

        elif choice == "5":
            # Print the redo stack
            print("\nRedo Stack: " + redo_stack.print_stack())
            
        elif choice == "6":
            print("Exiting Undo/Redo Manager.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    run_undo_redo()