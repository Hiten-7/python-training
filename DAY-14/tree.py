class Node:
    data = 0
    left = None
    right = None

    def __init__(self, val):
        self.data = val

class tree:
    def buildTree(self, lst):
        root = Node(lst[0])
        que = []
        que.append(root)
        j = 1
        while(len(que)!=0 and j<len(lst)):
            curr = que[0]
            del que[0]
            if lst[j] != None:
                newnode = Node(lst[j])
                curr.left = newnode
                que.append(newnode)
            j = j+2
        return root
    def preOrder(self, root):
        if root == None:
            return
        print(root.data, end=" ")
        self.preOrder(root.left)
        self.preOrder(root.right)

    def inOrder(self, root):
        if root == None:
            return
        self.inOrder(root.left)
        print(root.data, end=" ")
        self.inOrder(root.right)

    def postOrder(self, root):
        if root == None:
            return
        self.postOrder(root.left)
        self.postOrder(root.right)
        print(root.data, end=" ")

    def levelOrder(self, root):
        if root == None:
            return
        que = []
        que.append(root)
        while len(que) != 0:
            curr = que[0]
            print(curr.data, end=" ")
            del que[0]
            if curr.left != None:
                que.append(curr.left)
            if curr.right != None:
                que.append(curr.right)

    def height(self, root):
        if root == None:
            return 0
        left = self.height(root.left)
        right = self.height(root.right)

        return max(left, right) + 1

    m = 0
    def diameter(self, root):
        if root == None:
            return 0
        left = self.diameter(root.left)
        right = self.diameter(root.right)

        self.m = max(self.m, left + right)
        return 1 + max(left, right)

    c = 0
    def countnodes(self,root):
        if root == None:
            return
        self.c += 1
        self.countnodes(root.left)
        self.countnodes(root.right)

    def isEqual(self,root1,root2):
        if root1 == None and root2 == None:
            return True
        if root1 == None or root2 == None:
            return False
        if root1.data != root2.data:
            return False

        return root1.data == root2.data and self.isEqual(root1.left, root2.left) and self.isEqual(root1.right, root2.right)

    def isMirror(self,root1,root2):
        if root1 == None and root2 == None:
            return True
        if root1 == None or root2 == None:
            return False
        if root1.data != root2.data:
            return False

        return root1.data == root2.data and self.isMirror(root1.left, root2.right) and self.isMirror(root1.right, root2.left)


    def dlt(self,root):
        if root == None:
            return root
        que = []
        que.append(root)
        temp = None
        KeyNode = None
        while len(que) != 0:
            curr = que[0]
            del que[0]
            if curr.data == self.key:
                KeyNode = curr
            if curr.left != None:
                que.append(curr.left)
            if curr.right != None:
                que.append(curr.right)
            
        if KeyNode != None:
            KeyNode.data = curr.data
            return self.dltLastNode(root, temp)
        return root
    
    def dltLastNode(self,root,temp):
        que = []
        que.append(root)
        while len(que) != 0:
            curr = que[0]
            del que[0]
            if curr.left == temp:
                curr.left = None
            else :
                que.append(curr.left)
            if curr.right == temp:
                curr.right = None
            else :
                que.append(curr.right)
if __name__ == "__main__":
    mango = tree()

    tree = Node(10)
    tree.left = Node(20)
    tree.left.left = Node(40)
    tree.left.right = Node(50)
    tree.right = Node(30)

    tree2 = Node(10)
    tree2.left = Node(20)
    tree2.left.left = Node(40)
    tree2.left.right = Node(50)
    tree2.right = Node(30)
    tree2.left.left.left = Node(90)

    # tree.left.left.right = Node(100)
    # tree.left.right.right = Node(80)

    # print(mango.height(tree))

    # mango.countnodes(tree)
    # print(mango.c+1)
    # print(mango.isEqual(tree, tree2))

    print(mango.isMirror(tree,tree2))