# Task 2
class ProductNode:
  def __init__ (self, name, price):
    self.name = name
    self.price = price
    self.left = None
    self.right = None

class ProductBST:
  def __init__ (self):
    self.root = None

  # Function to insert a new product into the BST
  def insert_product (self, name, price):
    new_node = ProductNode(name, price)

    # If BST is empty, the new product becomes the root
    if self.root is None:
      self.root = new_node
      return

    current = self.root
    while True:
      # If the price is less than the current node's price, it goes to the left subtree
      if price < current.price:
        if current.left:
          current = current.left
        # If there is no left child, the new product becomes the left child
        else:
          current.left = new_node
          return

      # If the price is greater than the current node's price, it goes to the right subtree
      else:
        if current.right:
          current = current.right
        # If there is no right child, the new product becomes the right child
        else:
          current.right = new_node
          return
  # Function to perform in-order traversal using a stack
  def in_order_traversal_with_stack (self):
    stack = []
    current = self.root
    sorted_products = []

    while current or stack:
      # Traverse to the leftmost node and append nodes to stack on the way
      while current:
        stack.append (current)
        current = current.left

      # Pop the node from stack, add node to sorted list, and move to the right subtree
      current = stack.pop()
      sorted_products.append((current.name, current.price))
      current = current.right

    return sorted_products

# Create the product tree
store = ProductBST()
store.insert_product("Jacket", 45)
store.insert_product("Jeans", 50)
store.insert_product("Sneakers", 95)
store.insert_product("Belt", 20)
store.insert_product("Shirt", 15)
store.insert_product("Sunglasses", 30)

# Traverse through the tree to get the sorted list
sorted_products = store.in_order_traversal_with_stack()

# Print the sorted products list
print ("Sorted Products:")
for name, price in sorted_products:
  print(f"{name}: {price}")