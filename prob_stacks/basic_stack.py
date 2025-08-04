class Stack():
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)
        return
    
    def pop(self):
        return self.items.pop()
    
    def get_stack(self):
        return self.items
    
    def peek(self):
        return self.items[-1]

    def is_empty(self):
        return self.items == []

