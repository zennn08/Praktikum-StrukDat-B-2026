class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    # langkah 1
    def insert(self, data):
        new = Node(data)

        # langkah 2, jika tidak ada root
        if self.root == None:
            self.root = new
            return
        
        # langkah 3, jika ada root
        p = self.root
        q = self.root

        # langkah 4
        while q != None and new.data != p.data:
            # langkah 5
            p = q

            # langkah 6
            if new.data < p.data:
                q = p.left
            else:
                q = p.right

        # langkah 7
        # jika iya
        if new.data == p.data:
            print('data duplikat!')
            return
        
        # jika tidak, lanjut
        # langkah 8
        if new.data < p.data:
            #jika iya
            p.left = new
        else:
            p.right = new

        # selesai        

bst = BinarySearchTree()
bst.insert(67)
bst.insert(20)
bst.insert(23)
bst.insert(99)
bst.insert(25)

def in_order(node):
    if node is not None:
        in_order(node.left)
        print(node.data, end=' ')
        in_order(node.right)

in_order(bst.root)