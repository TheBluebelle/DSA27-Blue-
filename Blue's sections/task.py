from dsa.linked_list import Node

def push_front(self, value): #basically append to the front
    new = Node(value)
    new.next = self.head
    self.head = new
    self._size += 1

def append_end(self,value):
    new= Node(value)
    if new.next is None:
        self.head = new
    else:
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new
    self._size += 1

def append_index(self,value,index):
    if index <0 or index > self._size:
        raise IndexError("Index out of bounds")
    if index == 0:
       push_front(self,value)
    else:
        previous = self.head
        for i in range(index-1):
            previous = previous.next
        previous.next = Node(value, previous.next)
    self._size += 1

def pop_front(self): #remove from the front
    if self.head is None:
        raise IndexError("pop from empty list")
    old_head = self.head
    self.head = self.head.next
    self._size -= 1
    return old_head

def remove(self, value):
    if self.head is None:
        return False
    if self.head.value == value:
        self.head = self.head.next
        self._size -= 1
        return True
    previous = self.head
    while previous.next is not None:
        if previous.next.value == value:
            previous.next = previous.next.next
            self._size -= 1
            return True
        previous = previous.next
    return False

def remove_last(self):
    if self.head is None:
        raise IndexError("remove from empty list")
    if self.head.next is None:
        self.head = None
        self._size -= 1
        return
    previous = self.head
    while previous.next.next is not None:
        previous = previous.next
    previous.next = None
    self._size -= 1

def even(self):
    current = self.head
    while current is not None:
        if current.value % 2 == 0:
            print(current.value)
        current = current.next

def odd(self):
    current = self.head
    while current is not None:
        if current.value % 2 != 0:
            print(current.value)
        current = current.next

def min(self):
    if self.head is None:
        raise ValueError("min from empty list")
    min_value = self.head.value
    current = self.head.next
    while current is not None:
        if current.value < min_value:
            min_value = current.value
        current = current.next
    return min_value

def max(self):
    if self.head is None:
        raise ValueError("max from empty list")
    max_value = self.head.value
    current = self.head.next
    while current is not None:
        if current.value > max_value:
            max_value = current.value
        current = current.next
    return max_value

def sort(self): 
    if self.head is None:
        raise ValueError("sort from empty list")
    if self.head.next is None:
        raise ValueError("sort from single element list")
    current = self.head
    while current is not None:
        index = current.next
        while index is not None:
            if current.value > index.value:
                current.value, index.value = index.value, current.value
            index = index.next
        current = current.next
#holds one number and spins around the list to find the next number to swap with.
#If it finds a smaller number, it swaps them and continues until the end of the list.
#Then it moves to the next number and repeats the process until the entire list is sorted.

class stack_LinkedList():

    def __init__(self): #constructor
        self.head = None
        self._size = 0

    def push(self,value): #add
        new = Node(value)
        if self.head is None:
            self.head = new
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new
            self.head = new 
        self._size += 1

    def pop(self): #remove
        if self.head is None:
            raise IndexError("pop from empty stack")
        old_head = self.head
        self.head = self.head.next
        self._size -= 1 
        return old_head.value

    def peek(self): # look at the top value
        if self.head is None:
            raise IndexError("peek from empty stack")
        return self.head.value
    
class queue_LinkedList():
    
    def __init__(self): #constructor
        self.head = None
        self.tail = None
        self._size = 0

    def enqueue(self,value): #add
        new = Node(value)
        if self.tail is None:
            self.head = new
            self.tail = new
        else:
            self.tail.next = new
            self.tail = new
        self._size += 1

    def dequeue(self): #remove
        if self.head is None:
            raise IndexError("dequeue from empty queue")
        old_head = self.head
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return old_head.value

    def peek(self): # look at the front value
        if self.head is None:
            raise IndexError("peek from empty queue")
        return self.head.value
