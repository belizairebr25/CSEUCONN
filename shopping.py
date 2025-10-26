# Type code for classes here
class ItemToPurchase:
    def __init__(self, item_name = "none", item_price = 0, item_quantity = 0, item_description = "none"):
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity
        self.item_description = item_description
        self.total = self.item_quantity * self.item_price

    def print_item_description(self):
        print(f"{self.item_name}: {self.item_description}")

    def print_item_cost(self):
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price} = ${self.total}")

class ShoppingCart:
    def __init__(self, customer_name = "none", current_date = "January 1, 2016"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []#item objects for each item added via lookup

    def add_item(self, item):
        itemobj = lookup(item)
        #pass item name to lookup and return item object so that more info can be retrived
        self.cart_items.append(itemobj)
        
    def remove_item(self, item):
        try:
            itemobj = lookup(item)
            self.cart_items.remove(itemobj)
        except:
            print("Item does not exist")

    def modify_item(self, item):
        itemobj = lookup(item)
        if itemobj in self.cart_items:
            itemobj.item_quantity += 1            
        else:
            print("Item not found in cart. Nothing modified.")

    def get_num_items_in_cart(self):
        return len(self.cart_items)

    def get_cost_of_cart(self):
        #FIXME: needs to be the cost not the name
        j = 0
        for i in range(len(self.cart_items)):
            j += self.cart_items[i].item_price * self.cart_items[i].item_quantity
        return j 
    def print_total(self):
        if len(self.cart_items) > 0:
            print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
            print(f"Number of items: {self.get_num_items_in_cart()}")
            for i in range(len(self.cart_items)):
                print(f"{self.cart_items[i].item_name} {self.cart_items[i].item_quantity} @ ${self.cart_items[i].item_price} = {self.cart_items[i].item_quantity * self.cart_items[i].item_price}")
            print()
            print(f"Total: ${self.get_cost_of_cart()}")
        else:
            print("SHOPPING CART IS EMPTY")
    def print_descriptions(self):
        if len(self.cart_items) > 0:
            print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
            print()
            print("Item Descriptions")
            for i in range(len(self.cart_items)):
                print(f"{self.cart_items[i].print_item_description()}")
                
inventory = [[0, 0],[0, 0]]
#name, object
def lookup(name):
    #takes the name of an item then finds and returns the associated object
    if name == inventory[0][0]:
        return inventory[0][1]
    elif name == inventory[1][0]:
        return inventory[1][1]
    else:
        print("Lookup Error")

def print_menu():
    print("MENU")
    print("a - Add item to cart")
    print("r - Remove item from cart")
    print("c - Change item quantity")
    print("i - Output item's descriptions")
    print("o - Output shopping cart")
    print("q - quit")

def excecute_menu(action, cart):
    if action == "a":
        #FIXME: add item
        return 1
    elif action == "r":
        #FIXME: remove item
        return 1
    elif action == "c":
        #FIXME: change item quantity
        return 1
    elif action == "i":
        #FIXME: descriptions
        return 1
    elif action == "o":
        #FIXME: shopping cart
        return 1
    elif action == "q":
        #FIXME: returning 0 breaks the while loop to be implemented
        return 0
    else:
        print("Unexpected response")
    
if __name__ == "__main__":
    # Type main section of code here
    name = input("Enter customer's name:\n")
    date = input("Enter today's date:\n")
    cart = ShoppingCart(name, date)

    item1 = [0,0,0]
    print("Item 1")
    item1[0] = input("Enter the item name:\n")
    item1[1] = int(input("Enter the item price:\n"))
    item1[2] = int(input("Enter the item quantity:\n"))
    inventory[0][0] = item1[0]

    item2 = [0,0,0]
    print()
    print("Item 2")
    item2[0] = input("Enter the item name:\n")
    item2[1] = int(input("Enter the item price:\n"))
    item2[2] = int(input("Enter the item quantity:\n"))
    inventory[1][0] = item2[0]

    itemobj1 = ItemToPurchase(item1[0], item1[1], item1[2])
    inventory[0][1] = itemobj1
    itemobj2 = ItemToPurchase(item2[0], item2[1], item2[2])
    inventory[1][1] = itemobj2
    
    print()
    print("TOTAL COST")
    itemobj1.print_item_cost()
    itemobj2.print_item_cost()
    print()

    print(f"Total: ${itemobj1.total + itemobj2.total}")
