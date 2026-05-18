"""Buatlah struktur manual menggunakan Class.
1. Buat class Node dan class HistoryLinkedList.
2. Buat metode tambah_pencarian_linked(keyword) yang menambahkan node baru di posisi
Head.
o Catatan: Di LinkedList, Anda hanya perlu mengubah pointer next node baru ke head
lama.
3. Buat metode tampilkan_history() untuk mencetak riwayat."""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class HistoryLinkedList:
    def __init__(self):
        self.head = None
        
    def tambah_pencarian_linked(self, keyword:str):
       nodeBaru = Node(keyword)
       nodeBaru.next = self.head
       self.head = nodeBaru

    def tampilkan_history(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next
            print("null")

history = HistoryLinkedList()
history.tambah_pencarian_linked('google.com')
history.tambah_pencarian_linked('python.org')
history.tambah_pencarian_linked('w3school.com')

history.tampilkan_history()