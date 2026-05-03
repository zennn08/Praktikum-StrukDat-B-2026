"""
Bagian A — Double Linked List
Sistem daftar buku toko "Literasi"
Toko buku "Literasi" ingin mencatat daftar buku (judul & pengarang)
menggunakan Double Linked List agar bisa ditelusuri dari depan maupun belakang.
"""

#1. Buat class Node dengan atribut judul, pengarang, prev, dan next.
class Node:
    def __init__(self, judul, pengarang):
        self.judul = judul
        self.pengarang = pengarang
        self.prev = None
        self.next = None

#2. Buat fungsi insert_tail(), lalu tambahkan buku: Laskar Pelangi, Bumi Manusia,dan Sang Pemimpi.
def insert_tail(head, judul, pengarang):
    new_node = Node(judul, pengarang)

    if head is None:
        return new_node
    
    temp = head
    while temp.next:
        temp = temp.next

    temp.next = new_node
    new_node.prev = temp
    return head


#3. Buat fungsi print_forward() dan print_backward(), lalu jalankan keduanya.
def print_forward(head):
    print('Daftar Buku (urutan dari depan):')

    temp = head
    while temp:
        print(f'{temp.judul}, karya: {temp.pengarang}')
        temp = temp.next
    print()

def print_backward(head):
    print('Daftar Buku (urutan dari belakang):')
    if not head:
        return
    
    temp = head
    while temp.next:
        temp = temp.next

    while temp:
        print(f'{temp.judul}, karya: {temp.pengarang}')
        temp = temp.prev
    print()

#4. Buat fungsi delete_by_judul(), hapus buku "Bumi Manusia", lalu tampilkan list kembali.
def delete_by_judul(head, judul):
    temp = head
    while temp:
        if temp.judul == judul:
            if temp.prev:
                temp.prev.next = temp.next
            else:
                head = temp.next

            if temp.next:
                temp.next.prev = temp.prev
            break
        temp = temp.next

    return head

buku = None
buku = insert_tail(buku, 'Laskar Pelangi', 'Andrea Hirata')
buku = insert_tail(buku, 'Bumi Manusia', 'Pramoedya Ananta Toer')
buku = insert_tail(buku, 'Sang Pemimpi', 'Andrea Hirata')

print_forward(buku)
print_backward(buku)

buku = delete_by_judul(buku, 'Bumi Manusia')
print('List buku setelah dihapus:')
print_forward(buku)