class MinStack:
    def __init__(self):
        self.stack = []
        self.minStack = []
    
    def push(self, val: int):
        self.stack.append(val)

        if self.minStack:
            minVal = min(val, self.minStack[-1])
            self.minStack.append(minVal)
        else:
            self.minStack.append(val)

    def pop(self):
        self.stack.pop()
        self.minStack.pop()

    def top(self):
        return self.stack[-1]
    
    def getMin(self):
        #Tells me i want to keep track of 2 stacks?
        #One auto pushes the values the second compares and pushes the min
        #We need both of them to be in sync length wise so if the min value is [5] the min value stack will be [5]
        return self.minStack[-1]