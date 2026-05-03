class Node:
    def __init__(self, url):
        self.url = url
        self.next = None


class StackLinkedList:
    def __init__(self):
        self.head = None
        self.count = 0   
    def is_empty(self):
        return self.head is None

    def push(self, url):
        url_baru = Node(url)
        url_baru.next = self.head
        self.head = url_baru
        self.count += 1

    def pop(self):
        if self.is_empty():
            return "riwayat kosong"

        temp = self.head
        self.head = self.head.next
        self.count -= 1
        return temp.url

    def peek(self):
        if self.is_empty():
            return None
        return self.head.url

    def size(self):
        return self.count
    
riwayat = StackLinkedList()
riwayat.push("google.com")
riwayat.push("youtube.com")
riwayat.push("github.com")

print(riwayat.peek())   
print(riwayat.pop())    
print(riwayat.peek())  
print(riwayat.size())   