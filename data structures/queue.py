class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.reare = None
        self.front = None
        self.count = 0

    def enqueue(self, data):
        #insert value from the reare
        print(f"INserting value {data} into the queue")
        new_node = Node(1)

        #case 1. Queue is empty
        if(self.reare == None):
            self.front = new_node
            self.count += 1
        
        else:

        #case 2. Queue is nodes
            self.reare.next = new_node
        
        self.reare = new_node
        self.count += 1

    def dequeue(self) ->int:
        if(self.front == None):
            print("Queue is empty")
            return -100
        
        #take copy of the value
        #move to the next node
        return_data = self.front.data
        self.front = self.front.next

        #if their was only one element, queue become empty
        #in such case front also has pointed to none
        if(self.front == None):
            self.reare = None

        self.count -= 1
        return return_data
    
    def peek(self) -> int:
        if(self.front == None):
            print("queue is empty")
            return -100
        
        return self.front.data
    
    def get_count(self) ->int:
        return self.count
    
    def print_all_elements(self):
        if(self.froont == None):
            print("queue is empty")

        current_node = self.front
        print("Elements in the queue are")
        while(current_node != None):
            print(f"{current_node.data} -->")
    
        
