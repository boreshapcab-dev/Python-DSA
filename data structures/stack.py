class Node:

    def __init__(self , data):
        self.data = data
        self.next =  None

class Stack:

    def __init__(self):

        self.count = 0
        self.top = None

    def push(self , data):
        new_node = Node(data)

        new_node.next = self.top
        self.top = new_node
        self.count+=1
        print(f"pushed the value {data} to stack top")

    def pop(self) -> int:

        if(self.top == None):
            print("stack is empty can't performe pop operation")
            return -100
        
        data = self.top.data
        self.top = self.top.next
        self.count-=1
        print(f"poped the item from the stack {data}")
        return data
    
    def peek(self) ->int:

        if(self.top == None):
            print("can't performe the operations")
            return -100
        
        return self.top.data
    
    def get_count(self) -> int:
        print(f"There are {self.count} items in the stack")
        return self.count
    
    def print_all_values(self):
        if(self.top == None):
            print("stack is empty")
            return
        
        current_node = self.top
        print("elements in the stack are below")
        while(current_node is not None):
            print(f"{current_node.data}")
            current_node = current_node.next


if __name__ == "__main__":

    stack = Stack()

    stack.pop()
    stack.get_count()
    stack.print_all_values()

    stack.push(1)
    stack.get_count()
    stack.print_all_values()
    stack.pop()

    stack.push(1)
    stack.push(2)
    stack.push(3)
    stack.push(4)
    stack.push(5)
    stack.print_all_values()
    stack.pop()
    stack.print_all_values()


