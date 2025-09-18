# Import the Node class you created in node.py
from node import Node

# Implement your Queue class here
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

#Add methods to the Queue class:
    def enqueue(self, value):
        node = Node(value)
        if self.front is None:
            self.front = self.rear = node
        else:
            self.rear.next = node
            self.rear = node

#remove and return the value at the front of the queue
    def dequeue(self):
        if self.front is None:
            return None
        value = self.front.value
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return value

#return the value at the front without removing it
    def peek(self):
        if self.front is None:
            return None
        return self.front.value

#return True if the queue is empty, False otherwise
    def is_empty(self):
        return self.front is None

# iterate through the queue and yield each value
    def __iter__(self):
        current = self.front
        while current:
            yield current.value
            current = current.next

def run_help_desk():
    # Create an instance of the Queue class
    help_desk_queue = Queue()

    while True:
        print("\n--- Help Desk Ticketing System ---")
        print("1. Add customer")
        print("2. Help next customer")
        print("3. View next customer")
        print("4. View all waiting customers")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            name = input("Enter customer name: ")
            # Add the customer to the queue
            help_desk_queue.enqueue(name)
            print(f"{name} added to the queue.")
       
        elif choice == "2":
            # Help the next customer in the queue and return message that they were helped
            helped_customer = help_desk_queue.dequeue()
            if helped_customer is None:
                print("No customers in the queue.")
            else:
                print(f"Helped customer: {helped_customer}")

        elif choice == "3":
            # Peek at the next customer in the queue and return their name
            next_customer = help_desk_queue.peek()
            if next_customer is None:
                print("No customers in the queue.")
            else:
                print(f"Next customer: {next_customer}")

        elif choice == "4":
            # Print all name in the queue
            if help_desk_queue.is_empty():
                print("No customers in the queue.")
            else:
                customers = list(help_desk_queue)
                print(" -> ".join(customers))
            print("\nWaiting customers:")

        elif choice == "5":
            print("Exiting Help Desk System.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    run_help_desk()
