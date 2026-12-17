# Task 1
class OrderNode:
  def __init__ (self, customer, order):
    self.customer = customer
    self.order = order
    self.next = None

class OrderLinkedList:
  def __init__ (self):
    self.start = None

  # Function to add a customer/order to queue
  def insert_customer (self, customer, order):
    new_node = OrderNode(customer, order)

    # If queue is empty, make customer the first one in queue
    if self.start is None:
      self.start = new_node

    else:
      temp = self.start
      while (temp.next):
        temp = temp.next
      temp.next = new_node
    print (f"\nCustomer {customer} has been inserted to the queue.")

  # Function to delete customer from beginning of queue once order is completed
  def delete_customer (self):

    # If queue is empty, display that there are no more orders in queue to delete
    if self.start is None:
      print ("\nAll orders have been complete. No customers in queue.")

    else:
      temp = self.start
      self.start = self.start.next
      print (f"\nOrder {temp.order} for {temp.customer} has been completed and removed from queue.")

  # Function to display all orders currently in queue
  def display_all (self):

    #If queue is empty, display that queue is empty
    if self.start is None:
      print ("\nNo orders in queue.")

    else:
      print ("\nOrders in Queue:")
      temp = self.start
      while temp:
        print (f"Customer: {temp.customer} | Order: {temp.order}")
        temp = temp.next

def operations_menu():
  queue = OrderLinkedList()

  # Display the operations menu for user to choose from
  while True:
    print ("\n-----Queue Operations-----")
    print ("1. Insert a new customer/order")
    print ("2. Remove a customer/order from beginning of queue")
    print ("3. Display all orders currently in queue")
    print ("4. Exit")

    choice = int(input("Enter your choice from the menu above: "))

    # Functions are called based on user input
    if choice == 1:
      customer = input ("\nEnter customer name: ")
      order = input ("Enter customer's specific order: ")

      queue.insert_customer(customer, order)

    elif choice == 2:
      queue.delete_customer()

    elif choice == 3:
      queue.display_all()

    elif choice == 4:
      print ("\nExiting program now. Have a great day!")
      break

    else:
      print ("\nInvalid choice. Try again.")

operations_menu()

