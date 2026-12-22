# reguli cica

# 1. Every node is RED or BLACK.
# 2. The root is always BLACK.
# 3. Every NULL leaf is BLACK.
# 4. A RED node's children must both be BLACK (no two REDs in a row).
# 5. All paths from a node to its NULL leaves have the same number of BLACK nodes.


class Node:
    def __init__(self, data, color="red"):
        self.data = data
        self.color = color
        self.left = None
        self.right = None
        self.parent = None

class RedBlackTree:
    def __init__(self):
        self.NIL = Node(data=None, color="black")
        self.root = self.NIL


    #helpere 

    def rotate_left(self, x):
        y = x.right
        x.right = y.left
        if y.left != self.NIL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def rotate_right(self, y):
        x = y.left
        y.left = x.right
        if x.right != self.NIL:
            x.right.parent = y
        x.parent = y.parent
        if y.parent is None:
            self.root = x
        elif y == y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x
        x.right = y
        y.parent = x

    # + searchu
    def search(self, node, key):
        if node == self.NIL or key == node.data:
            return node
        if key < node.data:
            return self.search(node.left, key)
        return self.search(node.right, key)
    # + searchu

    def minimum(self, node):
        while node.left != self.NIL:
            node = node.left
        return node
    
    def transplant(self, u, v):
        if u.parent is None:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    # insert

    def insert(self, data):
        new_node = Node(data=data)
        new_node.left = new_node.right = self.NIL

        parent = None
        current = self.root

        while current != self.NIL:
            parent = current
            if new_node.data < current.data:
                current = current.left
            else:
                current = current.right

        new_node.parent = parent
        if parent is None:
            self.root = new_node
        elif new_node.data < parent.data:
            parent.left = new_node
        else:
            parent.right = new_node

        self.fix_insert(new_node)



    def fix_insert(self, z):
        while z.parent and z.parent.color == "red":
            if z.parent == z.parent.parent.left:
                y = z.parent.parent.right  # unchiu
                if y.color == "red":
                    z.parent.color = "black"
                    y.color = "black"
                    z.parent.parent.color = "red"
                    z = z.parent.parent
                else:
                    if z == z.parent.right:
                        z = z.parent
                        self.rotate_left(z)
                    z.parent.color = "black"
                    z.parent.parent.color = "red"
                    self.rotate_right(z.parent.parent)
            else:
                y = z.parent.parent.left
                if y.color == "red":
                    z.parent.color = "black"
                    y.color = "black"
                    z.parent.parent.color = "red"
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self.rotate_right(z)
                    z.parent.color = "black"
                    z.parent.parent.color = "red"
                    self.rotate_left(z.parent.parent)
        self.root.color = "black"


    #delete


    def delete(self, data):
        z = self.search(self.root, data)
        if z == self.NIL:
            print("not found")
            return

        y = z
        y_original_color = y.color
        if z.left == self.NIL:
            x = z.right
            self.transplant(z, z.right)
        elif z.right == self.NIL:
            x = z.left
            self.transplant(z, z.left)
        else:
            y = self.minimum(z.right)
            y_original_color = y.color
            x = y.right
            if y.parent == z:
                x.parent = y
            else:
                self.transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            self.transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color

        if y_original_color == "black":
            self.fix_delete(x)

    def fix_delete(self, x):
        while x != self.root and x.color == "black":
            if x == x.parent.left:
                w = x.parent.right
                if w.color == "red":
                    # Case 1
                    w.color = "black"
                    x.parent.color = "red"
                    self.rotate_left(x.parent)
                    w = x.parent.right
                if w.left.color == "black" and w.right.color == "black":
                    # Case 2
                    w.color = "red"
                    x = x.parent
                else:
                    if w.right.color == "black":
                        # Case 3
                        w.left.color = "black"
                        w.color = "red"
                        self.rotate_right(w)
                        w = x.parent.right
                    # Case 4
                    w.color = x.parent.color
                    x.parent.color = "black"
                    w.right.color = "black"
                    self.rotate_left(x.parent)
                    x = self.root
            else:
                w = x.parent.left
                if w.color == "red":
                    # Case 1
                    w.color = "black"
                    x.parent.color = "red"
                    self.rotate_right(x.parent)
                    w = x.parent.left
                if w.right.color == "black" and w.left.color == "black":
                    # Case 2
                    w.color = "red"
                    x = x.parent
                else:
                    if w.left.color == "black":
                        # Case 3
                        w.right.color = "black"
                        w.color = "red"
                        self.rotate_left(w)
                        w = x.parent.left
                    # Case 4
                    w.color = x.parent.color
                    x.parent.color = "black"
                    w.left.color = "black"
                    self.rotate_right(x.parent)
                    x = self.root
        x.color = "black"


#teste cu ajutoru lu geamanu

def print_tree(node, indent="", last=True, nil_node=None):
    if node != nil_node:
        print(indent, end="")
        if last:
            print("R----", end="")
            indent += "     "
        else:
            print("L----", end="")
            indent += "|    "
        print(str(node.data) + "(" + node.color + ")")
        print_tree(node.left, indent, False, nil_node)
        print_tree(node.right, indent, True, nil_node)

if __name__ == "__main__":
    rbt = RedBlackTree()
    
    values_to_insert = [55, 40, 65, 60, 75, 57]
    for val in values_to_insert:
        rbt.insert(val)
        
    print("Tree after insertions:")
    print_tree(rbt.root, "", True, rbt.NIL)
    
    print("\nSearching for 60:")
    result = rbt.search(rbt.root, 60)
    if result != rbt.NIL:
        print(result.data)
    
    print("\nSearching for 99:")
    result = rbt.search(rbt.root, 99)
    if result == rbt.NIL:
        print("not found")

    print("\nTree after deleting 40:")
    rbt.delete(40)
    print_tree(rbt.root, "", True, rbt.NIL)

    print("\nTree after deleting 65:")
    rbt.delete(65)
    print_tree(rbt.root, "", True, rbt.NIL)