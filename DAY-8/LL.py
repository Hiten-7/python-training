class Node:
    data = 0
    next = None
    
    def __init__(self,d):
        self.data = d

class Solution:
    def createnode(self,d):
        newnode = Node(d)
        return newnode
    
    def addAtHead(self,head,d):
        newnode = self.createnode(d)
        if head == None:
            head = newnode
            return head
        newnode.next = head
        head = newnode
        return head
    
    def addAtTail(self,head,d):
        newnode = self.createnode(d)
        temp = head
        if head == None :
            head = newnode
            return head
        while temp.next!= None:
            temp = temp.next

        temp.next = newnode
        return head
    
    def addAtIndex(self,head,d,n):
        newnode = self.createnode(d)
        if head == None: 
            head = newnode
            return head
        temp = head 
        if n == 1:
            head = self.addAtHead(head,d)
            return head
        for i in range(n-2):
            temp = temp.next
        newnode.next = temp.next
        temp.next = newnode
        return head
    
    def printlist(seld,head):
        if head == None:
            print("list is Empty")
            return
        temp = head 
        while temp!= None:
            print(temp.data, "->",end = "")
            temp = temp.next

    def deleteAtHead(self,head):
        head =head.next
        return head
    
    def deleteAtEnd(self,head):
        temp = head
        if head.next == None:
            return None
        while temp.next.next!=None:
            temp = temp.next
        temp.next = None
        return head
    
    def deleteWithData(self,head,key):
        if head == None or (head.next == None and head.data == key):
            return None
        
        if head.data == key:
            return head.next
        
        prev = None
        curr = head

        while (curr != None):
            if curr.data == key:
                prev.next = curr.next
                return head
            prev = curr
            curr = curr.next
            
        return head
    
    # def deleteAtIndex(self,head,n):
    #     if head == None:
    #         return None
        
    #     if n == 1:
    #         head = head.next
    #         return head
    #     temp1 = head
    #     temp2 = head
        
    #     if n == 2:
    #         temp1 = temp1.next
    #         temp2 = temp1.next   
    #         head = temp2         
    #         return head


    def findMiddleNode(self,head):
        if head == None:
            return -1
        if head.next == None:
            return
        slow = head
        fast = head 

        while fast.next != None and fast.next.next != None:
            fast = fast.next.next
            slow = slow.next
        if fast.next == None:
            print(slow.data)
        else :
            print(slow.data ,slow.next.data)

        return head
    
    # def findMiddleNode(self,head):
    #     if head == None:
    #         return -1

    #     slow = head
    #     fast = head

    #     while fast != None and fast.next != None:
    #         slow = slow.next
    #         fast = fast.next.next

    #     print("Middle Node =", slow.data)
    #     return head
    def reverseLL(self,head):
        prev = None
        curr = head
        while (curr!= None):
            fast = curr.next
            curr.next = prev
            prev = curr
            curr = fast

        return prev
    
    def reverseFirstKnodes(self,head,k):
        prev = None
        curr = head
        for i in range(k):
            fast = curr.next
            curr.next = prev
            prev = curr
            curr = fast
        head.next = fast

        return prev
    def reverseInKGroups(self,head,k):
        if head == None:
            return None
        prev = None
        curr = head
        for i in range(k):
            fast = curr.next
            curr.next = prev
            prev = curr
            curr = fast
        head.next = self.reverseInKGroups(fast,k)
        return prev
if __name__ == "__main__":
    s = Solution()
    head = s.createnode(10)
    head = s.addAtHead(head,5)
    head = s.addAtHead(head,1)
    head = s.addAtTail(head,20)
    head = s.addAtTail(head,30)
    head = s.addAtIndex(head,25,5)
    # head = s.deleteAtHead(head)
    # head = s.deleteAtEnd(head)
    # head = s.deleteWithData(head,25)
    # head = s.deleteAtIndex(head,2)#
    # head = s.findMiddleNode(head)
    # print()
    # head = s.reverseLL(head)
    s.printlist(head)
    print()
    # head = s.reverseFirstKnodes(head,3)
    # s.printlist(head)

    head = s.reverseInKGroups(head,3)
    s.printlist(head)