class MyQueue:
    def __init__(self):
   
        self.queue = []

    def enqueue(self, x):
        for i in range(0,10000):
            pass
        self.queue.append(x)

    def dequeue(self):
       self.queue.pop(0)

    def getFront(self):
       return self.queue[0]
       
    def getRear(self):
        if len(self.queue) > 0:
         return self.queue[len(self.queue)-1]
        
        return self.queue[0]
        

    def isEmpty(self):
        if len(self.queue) == 0 :
            return True
        return False

    def size(self):
        return len(self.queue)




""" 

har data structure k saare mthods jo stanadard hain wo yaad krlo ya kara do bass """