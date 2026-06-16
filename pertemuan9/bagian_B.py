#class Node dengan atribut nama dan next.
class Node:
    def __init__(self, nama):
        self.nama = nama
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
#fungsi insert_tail()
    def insert_tail(self, nama):
        pelanggan_baru = Node(nama)

        #kalau antrian masih kosong, node pertama menunjuk ke dirinya sendiri
        if self.head is None:
            self.head = pelanggan_baru
            self.tail = pelanggan_baru
            pelanggan_baru.next = self.head
        else:
            #sisipkan di belakang, terus sambung tail ke head lagi
            pelanggan_baru.next = self.head
            self.tail.next = pelanggan_baru
            self.tail = pelanggan_baru
#fungsi cetak antrian
    def print_antrian(self):
    
        #mulai dari head, putar satu kali sampai kembali ke head
        result = []
        current = self.head
        while True:
            result.append(current.nama)
            current = current.next
            if current == self.head:
                break

        print("  " + " → ".join(result) + f" → (kembali ke {self.head.nama})")
#fungsi delete antrian yang udah dilayani
    def delete_head(self):

        nama_dihapus = self.head.nama
        self.head = self.head.next
        self.tail.next = self.head

        print(f'"{nama_dihapus}" sudah dilayani dan keluar dari antrian.\n')


kasir = CircularLinkedList()

#menambahkan 4 pelanggan awal
kasir.insert_tail("Andi")
kasir.insert_tail("Budi")
kasir.insert_tail("Citra")
kasir.insert_tail("Dina")

print("====================================")
print("SISTEM ANTRIAN KASIR TOKO 'LITERASI'")
print("====================================")

#menampilkan antrian awal
print("\nAntrian awal:")
kasir.print_antrian()

#menambahkan pelanggan baru ado
print("\nMenambahkan pelanggan baru: Edo")
kasir.insert_tail("Edo")
print("Antrian setelah Edo masuk:")
kasir.print_antrian()

#menghapus andi (sudah dilayani)
print()
print("-" * 50)
kasir.delete_head()
print("Antrian setelah Andi selesai dilayani:")
kasir.print_antrian()