class ListNode:
    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val

        # pointers to next node
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache: dict[int, ListNode] = {}
        self.capacity = capacity

        # doubly tailed linked list
        self.head = ListNode() # dummy head, lru is next
        self.tail = ListNode() # dummy tail, mru is prev

        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        # move node to most recently used
        self.move_to_end(key)
        return self.cache[key].val

    def put(self, key: int, value: int) -> None:
        # if key already in cache
        if key in self.cache:
            # update value and move to most recently used
            self.cache[key].val = value
            self.move_to_end(key)
            return

        # pop lru once capacity is reached
        if len(self.cache) == self.capacity:
            self.pop_lru()

        self.cache[key] = ListNode(key, value)
        self.insert_tail(self.cache[key])

    def move_to_end(self, key: int) -> None:
        node = self.cache[key]

        # if node is already the mru, no need to move it
        # optional in this version of the algorithm using dummy nodes
        if node == self.tail.prev:
            return

        # disconnect node from linked list
        self.remove_node(node)

        # insert node back at tail
        self.insert_tail(node)

    def insert_tail(self, node: ListNode) -> None:
        tmp = self.tail.prev

        # connext tail and node
        self.tail.prev = node
        node.next = self.tail
        
        # connect tmp and node
        tmp.next = node
        node.prev = tmp

    def pop_lru(self) -> None:
        lru = self.head.next

        # remove lru from dictionary
        self.cache.pop(lru.key)
        # remove lru node
        self.remove_node(lru)

    def remove_node(self, node: ListNode) -> None:
        # get prev and next nodes and connect them
        prv = node.prev
        nxt = node.next

        # disconnect current node
        node.next = None
        node.prev = None
        
        # connect prev and next
        prv.next = nxt
        nxt.prev = prv 

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)