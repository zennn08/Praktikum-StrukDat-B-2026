class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, data):
        new = Node(data)

        #kalau root kosong
        if self.root is None:
            self.root = new
            return

        P = None
        Q = self.root

        while Q is not None:
            P = Q

            #cek duplikat
            if new.data == Q.data:
                print("data duplikat nggak boleh!")
                return

            elif new.data < Q.data:
                Q = Q.left
            else:
                Q = Q.right

        #insert node
        if new.data < P.data:
            P.left = new
        else:
            P.right = new

bst = BinarySearchTree()
bst.insert(12)
bst.insert(9)
bst.insert(99)
bst.insert(67)
bst.insert(35)

def in_order(node):
    if node is not None:
        in_order(node.left)
        print(node.data, end=' ')
        in_order(node.right)

in_order(bst.root)
