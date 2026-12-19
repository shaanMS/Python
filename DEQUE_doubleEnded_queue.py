class MyDeque:

    def __init__(self):
       self.list1 = []
        

    def addFront(self, x):
        self.list1.insert(0,x)

    def addBack(self, x):
        self.list1.append(x)

    def removeFront(self):
        if len(self.list1) == 0:
            return -1
        return self.list1.pop(0)
        
    def removeBack(self):
        if len(self.list1) == 0:
            return -1
        return self.list1.pop()

    def elementAtFront(self):
        if len(self.list1) == 0:
            return -1
        return self.list1[0]

    def elementAtBack(self):
        if len(self.list1) > 0:
         return self.list1[len(self.list1)-1]
        return -1
    def isEmpty(self):
         if len(self.list1) == 0:
             return True
         return False

    def size(self):
        return len(self.list1)