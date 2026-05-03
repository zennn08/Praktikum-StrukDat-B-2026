class Node:
    def __init__ (self, data):
        self.data = data
        self.left = None
        self.right=None

class binaryTree:
    def __init__(self):
        self.root = None

    def insert_manual (self):
            self.root = Node("a")
            self.root.left=Node('b')
            self.root.right=Node('c')
            self.root.left.left=Node('d')
            self.root.left.right=Node('e')
            self.root.right.left=Node('f')

    def traverse_preorder(self, node, hasil):
         if node:
              hasil.append(node.data)
              self.traverse_preorder(node.left, hasil)
              self.traverse_preorder(node.right, hasil)

    def traverse_inorder(self, node, hasil):
         if node:
              self.traverse_preorder(node.left, hasil)
              hasil.append(node.data)
              self.traverse_preorder(node.right, hasil)

    def traverse_postorder(self, node, hasil):
         if node:
              self.traverse_preorder(node.left, hasil)
              self.traverse_preorder(node.right, hasil)
              hasil.append(node.data)

    def get_leaf_nodes(self, node, leaf):
         if node:
            if node.left is None and node.right is None:
                   leaf.append(node.data)
            self.get_leaf_nodes(node.left, leaf)
            self.get_leaf_nodes(node.right, leaf)
              
              

preorder = []
inorder = []
postorder = []
leaf= []
bt=binaryTree()
bt.insert_manual()
bt.traverse_preorder(bt.root, preorder)
bt.traverse_inorder(bt.root, inorder)
bt.traverse_postorder(bt.root, postorder)
bt.get_leaf_nodes(bt.root, leaf)

print(f'preorder: {preorder}')
print(f'inorder : {inorder}')
print(f'postorder : {postorder}')
print(f'gudang ujung: {leaf}')





