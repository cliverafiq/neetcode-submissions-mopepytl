class newNode:

    def __init__(self, key, val, next, prev):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}
        self.head = newNode(None, None, None, None)
        self.tail = newNode(None, None, None, None)

        self.head.next = self.tail
        self.tail.prev = self.head
        

    def remove(self, node):
        prv = node.prev
        nxt = node.next

        prv.next = nxt
        nxt.prev = prv

    def insert(self, node):
        nxt = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = nxt
        nxt.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.remove(self.cache[key])
        self.insert(self.cache[key])
        return self.cache[key].val
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        
        node = newNode(key, value, None, None)
        self.cache[key] = node
        self.insert(node)

        if len(self.cache) > self.cap:
            rem = self.tail.prev
            self.remove(rem)
            del self.cache[rem.key]

        
        
