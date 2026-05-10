class Node:
    def __init__(self , data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self , data):
        new_node = Node(data)

        if(self.head == None):
            self.head = new_node
            return
        
        new_node.next = self.head
        self.head = new_node
        return
    
    def insert_at_end(self , data):
        new_node = Node(data)

        if(self.head == None):
            self.head = new_node
            return
        
        if(self.head.next == None):
            self.head.next = new_node
            return
        
        current_node = self.head
        while(current_node.next != None):
            current_node = current_node.next

        current_node.next  = new_node

    def delete_at_beginning(self):

        if(self.head== None):
            return
        
    def delete_at_end(self):
        if(self.head.next == None):
            self.head = None
            return
        
        self.head = self.head.next

        current_node = self.head
        while(current_node.next.next != None):
            current_node = current_node.next

        current_node.next = None
        


    


