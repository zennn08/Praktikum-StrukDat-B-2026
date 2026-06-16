#stack dengan list
class StackList:
    def __init__(self):
        self.stack = []

    #is_empty
    def is_empty(self):
        return len(self.stack) == 0

    #push
    def push(self, url):
        self.stack.append(url)

    #pop
    def pop(self):
        if self.is_empty():
            return None
        return self.stack.pop()
    
    #peek
    def peek(self):
        if self.is_empty():
            return None
        return self.stack[-1]
    
    #size
    def size(self):
        return len(self.stack)
    
#penggunaan
riwayat = StackList()
riwayat.push("google.com")
riwayat.push("youtube.com")
riwayat.push("github.com")

print(riwayat.peek())   
print(riwayat.pop())    
print(riwayat.peek())  
print(riwayat.size())   