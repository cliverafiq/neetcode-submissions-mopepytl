class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        
        self.right = Node(0, 0)
        self.left = Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node: Node):
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev

    def insert(self, node: Node):
        prev = self.right.prev
        nxt = self.right
        prev.next = node
        nxt.prev = node
        node.next = nxt
        node.prev = prev

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        else:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
        return (self.cache[key].val)

    def put(self, key: int, value: int) -> None:
        
        if key in self.cache.keys():
            print(self.cache[key].key)
            self.remove(self.cache[key])

        node = Node(key, value)
        
        self.cache[key] = node
        self.insert(self.cache[key])

        if len(self.cache) > self.capacity:
            tempKey = self.left.next.key
            self.remove(self.cache[tempKey])
            del self.cache[tempKey]
        