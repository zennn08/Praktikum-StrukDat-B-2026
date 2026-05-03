"""Gunakan class Node dan AntreanLinkedList.
1. Implementasikan fungsi insert_at_position(head, nama_pasien, posisi) seperti kode yang
kamu punya sebelumnya (menggunakan logika position - 2).
2. Tugas Tambahan: Tambahkan validasi sederhana. Jika posisi yang dimasukkan lebih besar
dari jumlah pasien yang ada, maka pasien tersebut otomatis diletakkan di paling akhir
(Append)."""

class Node:
    def __init__(self, nama_pasien):
        self.nama_pasien = nama_pasien 
        self.next = None

class AntreanLinkedList:
    def __init__(self):
        self.head = None
        
    def insert_at_position(self, nama_pasien, posisi):
        nodeBaru = Node(nama_pasien)
        if posisi <= 1 or self.head is None:
            nodeBaru.next = self.head
            self.head = nodeBaru
            return 

        current = self.head
        count = 1

        while current.next and count < posisi - 1:
            current = current.next
            count += 1

        nodeBaru.next = current.next
        current.next = nodeBaru

    def tampilkan_antrean(self):
        current = self.head
        posisi = 1

        while current:
            print(f"{posisi}. {current.nama_pasien}")
            current = current.next
            posisi += 1

antrean = AntreanLinkedList()

antrean.insert_at_position('pasien A (stabil)', 1)
antrean.insert_at_position('pasien B (stabil)', 2)
antrean.insert_at_position('pasien C (stabil)', 3)

antrean.insert_at_position('pasien D (darurat)', 2)


antrean.tampilkan_antrean()