class Node:
    def __init__(self , data):
        self.data = data
        self.next = None

class Singly_linked_list:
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
    
if __name__ == "__main__":

    list = Singly_linked_list()

    list.insert_at_beginning(10)
    list.insert_at_beginning(20)
    list.insert_at_beginning(30)

    print("List is created succsfully")
    print("Head node data is : ",list.head.data)
    print("Head node data is : ",list.head.next.data)
    #print("Head node data is : ",list.head.data.next.next.data)

    