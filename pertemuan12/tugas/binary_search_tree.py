class Node:
    def __init__ (self, id_buku, judul):
        self.id_buku = id_buku
        self.judul =judul
        self.left = None
        self.right=None

class binarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, id_buku, judul):
        node_baru= Node(id_buku, judul)
        if self.root is None:
            self.root= node_baru
            print(f"[insert]berhasil memasukkan: id {id_buku} - {judul}")
            return
        
        current =self.root

        while True:
            if id_buku < current.id_buku:
                if current.left is None:
                    current.left = node_baru
                    break
                else:
                    current = current.left

            elif id_buku > current.id_buku:
                if current.right is None:
                    current.right = node_baru
                    break
                else:
                    current = current.right

            else:
                print("id buku sudah ada")
                return
            
        print(f"berhasil memasukkan: id {id_buku} - {judul}")

    def search(self, id_buku):
        current = self.root
        while current is not None:
            if id_buku == current.id_buku:
                return current
            elif id_buku < current.id_buku:
                current = current.left
            else:
                current= current.right
        return None
    
    def traversal_inorder(self, current):
        if current is None:
            return
        
        if current.left is not None:
            self.traversal_inorder(current.left)

        print(f"{current.id_buku} - {current.judul}")
            
        if current.right is not None:  
            self.traversal_inorder(current.right)

    def get_min(self):
        current = self.root
        if current is None:
            return None
        
        while current.left is not None:
            current = current.left

        return current
    
    def get_max(self):
        current = self.root
        if current is None:
            return None
        
        while current.right is not None:
            current = current.right
        return current

    def height(self, current):
        if current is None:
            return -1
        
        left_height= self.height(current.left)
        right_height = self.height(current.right)

        return max(left_height, right_height)+1
    
bst = binarySearchTree()

print("SISTEM KATALOG PERPUSTAKAAN")
print("===========================")

bst.insert(50, "dasar pemrograman")
bst.insert(30, "struktur data")
bst.insert(70, "kecerdasan buatan")
bst.insert(20, "matematika diskrit")
bst.insert(40, "basis data")
bst.insert(60, "jaringan komputer")
bst.insert(80, "sistem operasi")

print()
print("koleksi buku (inorder traversal):")

bst.traversal_inorder(bst.root)

print()
print("mencari id 60")

hasil =bst.search(60)

if hasil:
    print(f"ditemukan, judul: {hasil.judul}")
else:
    print("data tidak ditemukan.")

print("mencari id 100")
hasil = bst.search(100)

if hasil:
    print(f"ditemukan, judul: {hasil.judul}")
else:
    print("data tidak ditemukan.")

min_buku = bst.get_min()
max_buku = bst.get_max()

print()
print(f"id terkecil: {min_buku.id_buku}")
print(f"id terbesar: {max_buku.id_buku}")

print(f"tinggi (height) tree: {bst.height(bst.root)}")