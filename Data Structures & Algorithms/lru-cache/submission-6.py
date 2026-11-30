class Node:
    def __init__(self, key, value):
        self.value = value
        self.key = key

        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        prv = node.prev
        nxt = node.next

        prv.next = nxt
        nxt.prev = prv
    
    def insert(self, node):
        prv = self.head
        nxt = self.head.next

        prv.next = node
        nxt.prev = node
        node.next = nxt
        node.prev = prv

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.remove(self.cache[key])
        self.insert(self.cache[key])
        return self.cache[key].value


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        
        node = Node(key, value)
        
        self.cache[key] = node
        self.insert(node)
        
        if self.capacity < len(self.cache):
            lru = self.tail.prev.key
            self.remove(self.cache[lru])
            del self.cache[lru]
    
        
        
        
