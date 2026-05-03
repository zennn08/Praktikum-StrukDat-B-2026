"""Bagian 1: Implementasi Menggunakan List Biasa
"""

class StackList:
    def __init__(self):
     self.items = [] # Menggunakan list bawaan Python

    def is_empty(self):
        return len(self.items) == 0

    def push(self, url):
        self.items.append(url)

    def pop(self):
        if self.is_empty():
            return 'stack kosong'
        return self.items.pop()
    
    def peek(self):
        if self.is_empty():
            return 'stack kosong'
        return self.items[-1]
    
    def size(self):
        return len(self.items)
    
link = StackList()

link.push('Google')
link.push('W3school')
link.push('Webtoon')

print('Browser history:', link.items)
print("Pop: ", link.pop())
print("Stack after Pop: ", link.items)
print("Peek: ", link.peek())
print("is_empty: ", link.is_empty())
print("Size: ", link.size())
print()


"""Bagian 2: Implementasi Menggunakan Linked List"""

class Node:
    def __init__(self, url):
        self.url = url
        self.next = None

class StackLinkedList:
    def __init__(self):
        self.top = None
        self.count = 0 # Variabel bantuan untuk melacak ukuran
    
    def is_empty(self):
        return self.size == 0
    
    def push(self, url):
        node_baru = Node(url)
        if self.top:
            node_baru.next = self.top
        self.top = node_baru
        self.count += 1

    def pop(self):
        if self.is_empty():
            return 'History kosong'
        ambil = self.top
        self.top = self.top.next
        self.count -= 1
        return ambil.url

    def peek(self):
        if self.is_empty():
            return 'History kosong'
        return self.top.url
    
    def size(self):
        return self.count
    
url = StackLinkedList()
url.push('drive')
url.push('google')
url.push('webtoon')

print("Peek: ", url.peek())
print("Pop: ", url.pop())
print("isEmpty: ", url.is_empty())
print("Size: ", url.size())