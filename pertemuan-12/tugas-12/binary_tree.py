class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None

#insert_manual(): Membangun pohon sesuai struktur yang ditentukan di skenario.
    def insert_manual(self):
        root = Node('A')
        nodeB = Node('B') 
        nodeC = Node('C')
        nodeD = Node('D')
        nodeE = Node('E')
        nodeF = Node('F')

        #susun tree sesuai skenario
        self.root = root
        root.left = nodeB
        root.right = nodeC
        nodeB.left = nodeD
        nodeB.right = nodeE
        nodeC.right = nodeF

# traverse_preorder(): Menampilkan urutan gudang dengan metode Pre-Order.
    def traverse_preorder(self, node):
        if node is None:
            return
        print(node.data, end="-")
        self.traverse_preorder(node.left)
        self.traverse_preorder(node.right)

# traverse_inorder(): Menampilkan urutan gudang dengan metode In-Order.
    def traversse_inorder(self,node):
        if node is None:
            return
        self.traversse_inorder(node.left)
        print(node.data, end='-')
        self.traversse_inorder(node.right)

# traverse_postorder(): Menampilkan urutan gudang dengan metode Post-Order.
    def traverse_postorder(self, node):
        if node is None:
            return
        self.traverse_postorder(node.left)
        self.traverse_postorder(node.right)
        print(node.data, end=', ')

# get_leaf_nodes(): Menampilkan daftar gudang yang merupakan Leaf Node (gudang ujungyang tidak punya cabang lagi).
    def get_leaf_nodes(self, node):
        if node is not None:
            if node.left == None and node.right == None:
                print(node.data, end=' ')
            self.get_leaf_nodes(node.left)
            self.get_leaf_nodes(node.right)

hasil = BinaryTree()

print('SISTEM DISTRIBUSI "CEPAT SAMPAI"')
print('=================================')
print('[INFO] Membangun struktur gudang...')
print('[INFO] Struktur berhasil dibuat.')

hasil.insert_manual()
print('HASIL AUDIT:')
print('\n1. Pre-Order: ', end=' ')
hasil.traverse_preorder(hasil.root)

print('\n2. In-Order: ', end=' ')
hasil.traversse_inorder(hasil.root)

print('\n3. Post-Order: ', end=' ')
hasil.traverse_postorder(hasil.root)

print('\n[DATA] Gudang ujung(Leaf Nodes): ', end='')
hasil.get_leaf_nodes(hasil.root)
print('\n====================================')
print('Audit selesai.')