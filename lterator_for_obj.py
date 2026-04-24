def __iter__(self):
        return SLLIterator(self.start)
class SLLIterator:                           #(we have to make this iterable)
    
    def __init__(self, start):
        self.current = start
        
    def __iter__(self):
        return self
    
    def __next__(self):
        if not self.current:
            raise StopIteration
        data = self.current.item 
        self.current = self.current.next
        return data