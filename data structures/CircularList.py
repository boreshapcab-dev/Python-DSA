class Node:

    def __init__(self, data):
        self.data = data
        self.next = None

class CircularList:

    def __init__(self):
        self.tail = None
   
    #This function insert a node after tail(start)
    #if their a node at the start then it is a 2nd node
    #tail node remains same
    
    def insert_at_beginning(self, data):
        #create new_node

        new_node = Node(data)
        #empty list
        if (self.tail == None):
            self.tail = new_node
            new_node.next = new_node
            return
        
        #single node / multi node
        new_node.next = self.tail.next
        self.tail.next = new_node

    #insert node at the tail and new node becomes tail
    def insert_at_tail(self, data):
        new_node = Node(data)

        #empty list
        self.tail = None
        self.tail = new_node
        new_node.next = new_node
        return
    
    # don't know the address of of node before tail node
    #single node / multi node

        
        new_node.next = self.tail.next
        self.tail.next = new_node
        self.tail = new_node
        
    
    #delete the node after the tail
    #tail becomes same
    def delete_at_beginning(self):
        #List is empty
        if(self.tail == None):
            print("List is empty")
            return
        
        #single node then list become empty
        if(self.tail.next == self.tail):
            self.tail = None
            return
        
        # 2 or more nodes
        self.tail.next = self.tail.next.next 

    #Node beforetail becomes the new tail
    #don't know the address of the node before tail node
    #we have to traverse to reach their

    def delete_at_tail(self):
        #Empty list
        if (self.tail == None):
            return
        
        #single node
        #if (self.tail.next = self.tail):
            self.tail = None
            return
        
        # 2 or more nodes
        #find the ref to the node previous to the current node
        new_tail = self.tail.next
        while(new_tail.next != self.tail):
            new_tail = new_tail.next

        new_tail.next = self.tail.next
        self.tail = new_tail
        
    


