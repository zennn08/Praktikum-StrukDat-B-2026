class Node:
    def __init__(self, id_buku, judul):
        self.id_buku = id_buku
        self.judul = judul 
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, id_buku, judul):
        node_baru = Node(id_buku, judul)

        if self.root == None:
            self.root = node_baru
            print(f'[INSERT] berhasil memasukkan: ID {id_buku} - {judul}')
            return
        
        p = None
        q = self.root #q = node yg sedang di cek

        while q != None:
            p = q

            if id_buku < q.id_buku:
                q = q.left
            elif id_buku > q.id_buku:
                q = q.right
            else:
                print('ID duplikat')
                return

        if id_buku < p.id_buku:
            p.left = node_baru
        else:
            p.right = node_baru
        
        print(f'[INSERT] berhasil memasukkan: ID {id_buku} - {judul}')

    def search(self, id_buku):
        q = self.root

        while q != None:
            if id_buku == q.id_buku:
                print(f'[SEARCH] mencari ID {id_buku}...')
                print(f'Ditemukan! judul: {q.judul}')
                return q
            elif id_buku < q.id_buku:
                q = q.left
            else:
                q = q.right
        
        print(f'[SEARCH] Mencari ID {id_buku}...')
        print(f'Data tidak ditemukan')
        return 

    def trasversal_inorder(self, node):
        if node != None:
            self.trasversal_inorder(node.left)
            print(f'{node.id_buku} - {node.judul}')
            self.trasversal_inorder(node.right)

    def get_min(self):
        q = self.root
        while q.right != None: #jika node sebelah kiri berisi
            q = q.right
        return q
    
    def get_max(self):
        q = self.root
        while q.right != None:
            q = q.right
        return q
    
    def height(self, node):
        if node == None:
            return -1
        
        left_h = self.height(node.left)
        right_h = self.height(node.right)
        return max(left_h, right_h) + 1

#pemanggilan fungsi
print('SISTEM KATALOG PERPUSTAKAAN "ILMU TERANG"')
print('==========================================')
tes = BinarySearchTree()
tes.insert(50, 'Dasar pemrograman')
tes.insert(30, 'Struktur data')
tes.insert(70, 'Kecerdasan buatan')
tes.insert(20, 'Matematika diskrit')
tes.insert(40, 'Basis data')
tes.insert(60, 'Jaringan Komputer')
tes.insert(80, 'Sistem operasi')

tes.search(60)
tes.search(100)

print('\n[INFO] Koleksi buku(In-order traversal):')
tes.trasversal_inorder(tes.root)

id_kecil = tes.get_min()
id_besar = tes.get_max()
print(f'\n[STATISTIK] ID terkecil: {id_kecil.id_buku}')
print(f'[STATISTIK] ID terbesar:{id_besar.id_buku}')

print(f'\n[INFO] Tinggi Tree: {tes.height(tes.root)}')
print('=========================================')
print('Simulasi selesai')