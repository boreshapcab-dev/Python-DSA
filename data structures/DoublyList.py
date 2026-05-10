class Node:
    def __init__(self , data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self , data):
        new_node = Node(data)

        #List is empty
        if(self.head == None):
            self.head = new_node
            return

        #List has one or more node
        new_node.next = self.head # 1
        self.head.pre = new_node # 2
        self.head = new_node # 3

    def insert_at_end(self , data):
        new_node = Node(data)
        #List is empty
        if(self.head == None):
            self.head = new_node
            return

        #List has 1 node
        if(self.head.next == None):
            self.head.next = new_node
            new_node.prev = self.head
            return
    
        #More than 1 node

        current_node = self.head
        while(current_node.next != None):
            current_node = current_node.next

        current_node.next = new_node
        new_node.prev = current_node

    def insert_at_position(self, data, target_position):
        if(target_position <= 0):
            print("Invalid position")
            return
        if(self.head == None and target_position != 1):
            print("Invalid position")
            return
        
        
        if(self.head.next == None and target_position > 2):
            print("Invalid position")

        if(target_position == 1):
            self.insert_at_beginning(data)
            return
        current_position = 1
        current_node = self.head
        while(current_node != None and current_position < target_position):
            current_position = current_position + 1
            current_node = current_node.next

        if(current_node == None):
            print("Invalid position")
            return
        
        new_node = Node(data)

        if(current_node.next != None):
            current_node.next.prev = new_node #1
            new_node.next = current_node.next #2

        #These are neede  for both inserting between and insert at the end
        current_node.next = new_node #3
        new_node.prev = current_node #4
        

def insert_at_beginning_test(dlist = DoublyLinkedList):
    dlist.insert_at_beginning(10)
    dlist.insert_at_beginning(20)



if __name__ == "__main__":
    dlist = DoublyLinkedList()

    insert_at_beginning_test(dlist)