'''
Node {
	int data,
    Node* node
}
'''
'''
This function should return head of merged linked list
'''

def reverseList(head):
    prev = None
    curr = head
    while curr:
        next_temp = curr.next  
        curr.next = prev       
        prev = curr            
        curr = next_temp       
    return prev 


def addOne(A):
    head = reverseList(A)
    curr = head
    prev = None  
    carry = 1   
    
    while curr:
        sum_val = curr.data + carry
        curr.data = sum_val % 10
        carry = sum_val // 10
        
        if carry == 0:
            break
            
        prev = curr
        curr = curr.next
        
    if carry > 0:
        prev.next = Node(carry) 
    new_head = reverseList(head)
    
    return new_head
  
