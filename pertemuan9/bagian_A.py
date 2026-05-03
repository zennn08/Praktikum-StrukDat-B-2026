#class Node dengan atribut judul, pengarang, prev, dan next.
class Node:
    def __init__(self, judul, pengarang):
        self.judul = judul
        self.pengarang = pengarang
        self.prev = None
        self.next = None

#fungsi insert_tail()
class DoubleLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
 
    def insert_tail(self, judul, pengarang):
        buku_baru = Node(judul, pengarang)
 
        #kalau list masih kosong, node pertama jadi head sekaligus tail
        if self.head is None:
            self.head = buku_baru
            self.tail = buku_baru
        else:
            #sambung node baru ke ujung belakang
            buku_baru.prev = self.tail
            self.tail.next = buku_baru
            self.tail = buku_baru

#fungsi print_forward() dan print_backward().
    #fungsi print_forward() untuk mencetak daftar dari depan ke belakang
    def print_forward(self):
        print("Daftar Buku (Depan ke Belakang):")
 
        current = self.head
        urutan = 1
        while current is not None:
            print(f"  {urutan}. {current.judul} - {current.pengarang}")
            current = current.next
            urutan += 1
        print()
    #fungsi print_backward() untuk mencetak daftar dari belakang ke depan
    def print_backward(self):
        print("Daftar Buku (Belakang ke Depan):")
 
        current = self.tail
        urutan = 1
        while current is not None:
            print(f"  {urutan}. {current.judul} - {current.pengarang}")
            current = current.prev
            urutan += 1
        print()
 
#fungsi delete_by_judul()
    def delete_by_judul(self, judul):
           
            current = self.head
            while current is not None:
                if current.judul == judul:
                    #untuk node yang dihapus adalah satu satunya node
                    if current.prev is None and current.next is None:
                        self.head = None
                        self.tail = None
    
                    #untuk node yang dihapus adalah head
                    elif current.prev is None:
                        self.head = current.next
                        self.head.prev = None
    
                    #untuk Node yang dihapus adalah tail
                    elif current.next is None:
                        self.tail = current.prev
                        self.tail.next = None
    
                    #untuk node yang dihapus ada di tengah
                    else:
                        current.prev.next = current.next
                        current.next.prev = current.prev
    
                    print(f'Buku "{judul}" berhasil dihapus dari daftar.\n')
                    return
    
                current = current.next
    
            print(f'Buku "{judul}" tidak ditemukan dalam daftar.\n')

toko = DoubleLinkedList()
#menambahkan buku: Laskar Pelangi, Bumi Manusia, dan Sang Pemimpi.
toko.insert_tail("laskar pelangi", "Andrea Hirata")
toko.insert_tail("Bumi Manusia", "Pramoedya Ananta Toer")
toko.insert_tail("Sang Pemimpi", "Andrea Hirata")

print("====================================")
print("SISTEM DAFTAR BUKU TOKO 'LITERASI'")
print("====================================" * 50)

#menampilkan dari depan
toko.print_forward()
#menampilkan dari belakang
toko.print_backward()

#menghapus buku salah satu buku
toko.delete_by_judul("Bumi Manusia")

#tampilkan list kembali setelah salah satu buku dihapus.
toko.print_forward()
toko.print_backward()