class Node:
    '''representasi satu node dalam binary tree'''
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    '''implementasi binary tree'''
    def __init__(self):
        self.root = None

    def insert_root(self, data):
        self.root = Node(data)

    def insert_left(self, parent_node, data):
        '''memasukkan chlid kiri dari suatu node'''
        if parent_node.left is None:
            parent_node.left = Node(data)
        else:
            new_node = Node(data)
            new_node.left = parent_node.left
            parent_node.left = new_node

    def insert_right(self, parent_node, data):
        '''memasukkan child kanan dari suatu node'''
        if parent_node.right is None:
            parent_node.right = Node(data)
        else:
            new_node = Node(data)
            new_node.right = parent_node.right
            parent_node.right = new_node

#pemanggilan
tree = BinaryTree()
tree.insert_root('F')
tree.insert_left(tree.root, 'B')
tree.insert_right(tree.root, 'G')

tree.insert_left(tree.root.left, 'A')

tree.insert_left(tree.root.right, 'D')
tree.insert_right(tree.root.right, 'I')

tree.insert_left(tree.root.right.left, 'C')
tree.insert_right(tree.root.right.left, 'E')

tree.insert_left(tree.root.right.right, 'H')



def in_order(node):
    if node is not None:
        in_order(node.left)
        print(node.data, end=' ')
        in_order(node.right)

in_order(tree.root)
 