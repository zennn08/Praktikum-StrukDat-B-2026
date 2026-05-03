"""
Bagian B — Circular Linked List
Sistem antrian kasir toko "Literasi"
Kasir toko menggunakan Circular Linked List untuk antrian pelanggan. Antrian
awal: Andi → Budi → Citra → Dina → (kembali ke Andi).
"""
# 1. Buat class Node dengan atribut nama dan next. Buat fungsi insert_tail() dantambahkan 4 pelanggan.
class Node:
    def __init__(self, nama):
        self.nama = nama
        self.next = None

def insert_tail(head, nama):
    new_node = Node(nama)

    if head is None:
        new_node.next = new_node
        return new_node
    
    temp = head
    while temp.next != head:
        temp = temp.next

    temp.next = new_node
    new_node.next = head
    return head

#2. Buat fungsi print_antrian() untuk menampilkan satu putaran antrian.
def print_antrian(head):
    print('Antrian kasir toko "Literasi": ')
    if head is None:
        return
    
    temp = head
    while True:
        print(temp.nama)
        temp = temp.next

        if temp == head:
            break


#4. Buat fungsi delete_head(), hapus Andi (sudah dilayani), lalu tampilkan antrian.
def delete_head(head, nama):
    if head.nama == nama:
        last = head
        while last.next != head:
            last = last.next
        
        head = head.next
        last.nest = head
        return head

#3. Tambahkan pelanggan baru Edo di akhir antrian menggunakan insert_tail(), lalutampilkan antrian.
antri = None
antri = insert_tail(antri, 'andi')
antri = insert_tail(antri, 'budi')
antri= insert_tail(antri, 'citra')
antri = insert_tail(antri, 'dina')

print_antrian(antri)

print()
print('Menambahkan antrian:')
antri = insert_tail(antri, 'edo')
print_antrian(antri)

print()
antri = delete_head(antri, 'andi')
print('=== List antrian terbaru ===')
print_antrian(antri)