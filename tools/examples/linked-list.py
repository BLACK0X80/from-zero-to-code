class Node:
    def __init__(self, value, nxt=None):
        self.value = value
        self.next = nxt

def build(values):
    head = None
    for item in reversed(values):
        head = Node(item, head)
    return head

def to_list(head):
    result = []
    while head is not None:
        result.append(head.value)
        head = head.next
    return result

head = build([1, 2, 3])
print(head.value, head.next.value)
print(to_list(head))
