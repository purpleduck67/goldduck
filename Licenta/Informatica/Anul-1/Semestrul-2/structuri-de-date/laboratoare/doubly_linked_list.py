class Node:
    def  __init__(self,node_value):
        self.data_node=node_value
        self.prev_node=None
        self.next_node=None

#insertion

def push_front(head_of_list, node_value):
    
    new_node =Node(node_value)
    new_node.prev_node=None
    new_node.next_node=head_of_list

    if head_of_list is not None:
        head_of_list.prev_node=new_node

    return new_node


def push_back(back_of_list, node_value):
    
    new_node =Node(node_value)
    if back_of_list is None:
        back_of_list=new_node
    else:
        node =back_of_list
        while node.next_node is not None:
            node = node.next_node  
        node.next_node=new_node
        new_node.prev_node=node

    return back_of_list


def insert(head_of_list, node_value, position):

    new_node=Node(node_value)
    if position==1:
        new_node.next_node=head_of_list
        if head_of_list is not None:
            head_of_list.prev_node=new_node
        return new_node
 
    
    current_node=head_of_list

    for _ in range(1, position-1):
        if current_node is None:
            break
        current_node=current_node.next_node

    if current_node is None:
        return head_of_list
    
    new_node.prev_node=current_node
    new_node.next_node=current_node.next_node
    current_node.next_node=new_node

    if new_node.next_node is not None:
        new_node.next_node.prev_node=new_node

    return head_of_list


# search

def search(node, value):
    position = 1
    while node is not None:
        if node.data_node == value:
            return position
        node     = node.next_node
        position += 1
    print("not found")
    return -1
    


# delete    

def delete_front(node):

    if node is None:
        return None
    
    node=node.next_node
    if node is not None:
        node.prev_node=None

    return node

def delete_back(head):
    if head is None:
        return None
 
    node = head
    while node.next_node is not None:
        node = node.next_node
 
    if node.prev_node is not None:
        node.prev_node.next_node = None
        return head
    else:
        return None    


def delete(head, position):
    if head is None:
        return head
 
    curr = head
 
    for i in range(1, position):
        if curr is None:
            return head
        curr = curr.next_node
    if curr is None:
        return head
 
    if curr.prev_node is not None:
        curr.prev_node.next_node = curr.next_node
 
    if curr.next_node is not None:
        curr.next_node.prev_node = curr.prev_node
 
    if head == curr:
        head = curr.next_node
 
    return head

#tests

def print_list(node):
    values = []
    while node is not None:
        values.append(str(node.data_node))
        node = node.next_node
    print(" <-> ".join(values) if values else "Empty")

head = None

print("1. Testing Push Front & Push Back...")
head = push_back(head, 10)
head = push_back(head, 20)
head = push_front(head, 5)
print_list(head)
print("\n2. Testing Insert (Middle and Front)...")
head = insert(head, 15, 3)
head = insert(head, 1, 1)
print_list(head)

print("\n3. Testing Search...")
target = 15
pos = search(head, target)
print(f"Value {target} found at position: {pos} (Expected: 4)")

missing_target = 99
pos_missing = search(head, missing_target)
print(f"Value {missing_target} search result: {pos_missing} (Expected: -1)")

print("\n4. Testing Deletions...")
head = delete_front(head)
print_list(head)
head = delete_back(head)
print_list(head)
head = delete(head, 2)
print_list(head)

head = delete_front(head)
head = delete_back(head)
print("List after deleting all elements:")
print_list(head) 