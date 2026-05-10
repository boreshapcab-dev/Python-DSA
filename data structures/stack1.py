class Node:

    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:

    def __init__(self):
        self.count = 0
        self.top = None

    def push(self, data):
        new_node = Node(data)

        new_node.next = self.top
        self.top = new_node
        self.count+=1

    def pop(self, data):
        if(self.top == None):
            print("cant perform pop operation")
            return -100
        
        data = self.top.data
        self.top = self.top.next
        self.count-=1
        return
    
    def peek(self):
        if(self.top == None):
            print("Stack is empty")
            return -100
        
        return self.top.data
    
    def get_count(self):
        return self.count
    
    def print_all_values(self):
        if(self.top == None):
            print("stack is empty")

            

    