from linked_list import Node
from linked_list import SinglyLinkedList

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

    
def insert_delete_at_given_position(list: SinglyLinkedList):
    list.insert_at_position(10, -1)
    list.delete_at_position(-1)

    list.insert_at_position(10, 1)
    list.delete_at_position(1)

    list.insert_at_end(10)
    list.insert_at_end(20)
    list.insert_at_end(30)

    list.insert_at_position(15, 2)
    list.insert_at_position(40, 4)

    insert_delete_at_given_position(list)

if __name__ == "__main__":
     
     list = SinglyLinkedList

     insert_delete_at_given_position(list)


