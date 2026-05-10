# Class which represent the node in a singly linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Class implements all the operations for singly linked list
class SinglyLinkedList:
    def __init__(self):
        self.head = None
    
    # This function add the node at the beginning
    # This needs to handle two scenarios/cases
    # 1) When list is empty
    # 2) List has some elements
    def insert_at_beginning(self, data):
        # Create a new node
        new_node = Node(data)

        # Case 1: If the list is empty, make the new node as head
        if (self.head == None):
            self.head = new_node
            return
        
        # Case 2: If the list is not empty, make the new node as head and point to the old head
        new_node.next = self.head
        self.head = new_node
        return

    # This function adds the node at the end of the linked list
    # It needs to handle two cases
    # 1. When list is empty
    # 2. When list has only one node 
    # 3. When list has more than one node 

    def insert_at_end(self, data):
        # Create an object of type Node
        new_node = Node(data)
        
        # 1 When list is empty
        if (self.head == None):
            self.head = new_node
            return
        
        # 2 When list has only one node 
        if (self.head.next == None):
            self.head.next = new_node
            return
        
        # 3 When there are more than one node loop till the last node
        current_node = self.head
        while (current_node.next != None):
            current_node = current_node.next

        # Set the last node next to the new node
        current_node.next = new_node
        return

    def print_list(self):
        # When list is empty
        if (self.head == None):
            print("List is empty")
            return
        
        current_node = self.head

        #while (current_node.next != None):
        while (current_node != None):
            print (str(current_node.data) + " --> ")
            current_node = current_node.next
    
    def search(self, key):
        # When list is empty
        if (self.head == None):
            print("List is empty")
            return
        
        current_node = self.head

        #while (current_node.next != None):
        while (current_node != None):
            print (str(current_node.data) + " --> ")
            
            if (key == current_node.data):
                print("Given key is present in the list")
                return
            
            current_node = current_node.next
        
        print("Given key is not present in the list")

    def delete_at_beginning(self):
        # List is empty
        if (self.head == None):
            return

        # List has only one node
        if (self.head.next == None):
            self.head = None
            return
             
        # two or more nodes present 
        self.head = self.head.next

    def delete_at_end(self):
        # list is empty
        if (self.head == None):
            return
        
        # List has one node 
        if (self.head.next == None):
            self.head = None
            return

        # We have 2 more more nodes in the list 
        current_node = self.head
        while (current_node.next.next != None):
            current_node = current_node.next

        current_node.next = None

    def insert_at_position(self, data, insert_position):
        # Position is invalid 
        if (insert_position <= 0):
            print("Invalid position")
            return
        
        # Insert at the first position
        if (insert_position == 1):
            self.insert_at_beginning(data)
            return

        # Insert at positions 2 or greater 
        current_node = self.head
        current_position = 1

        while current_position < insert_position-1 and current_node is not None:
            current_position = current_position + 1
            current_node = current_node.next
        
        if (current_node == None):
            print("Invalid position, there are lesser number of nodes")
            return
        
        new_node = Node(data)
        new_node.next = current_node.next #1
        current_node.next = new_node #2
        

    def delete_at_position(self, delete_position):
        # Position is invalid 
        if (delete_position <= 0):
            print("Invalid position")
            return
        
        # Insert at the first position
        if (delete_position == 1):
            self.delete_at_beginning()
            return

        # Insert at positions 2 or greater 
        current_node = self.head
        current_position = 1

        while current_position < delete_position-1 and current_node is not None:
            current_position = current_position + 1
            current_node = current_node.next
        
        if (current_node == None):
            print("Invalid position, there are lesser number of nodes")
            return
        
        current_node.next = current_node.next.next

def insert_delete_at_given_position(lst: SinglyLinkedList):
    lst.insert_at_position(10, -1)
    lst.delete_at_position(-1)

    lst.insert_at_position(10, 1)
    lst.delete_at_position(1)

    lst.insert_at_end(10)
    lst.insert_at_end(20)
    lst.insert_at_end(30)

    lst.insert_at_position(15, 2)
    lst.insert_at_position(40, 4)


if __name__ == "__main__":
    lst = SinglyLinkedList()   # ✅ Create object
    insert_delete_at_given_position(lst)
    