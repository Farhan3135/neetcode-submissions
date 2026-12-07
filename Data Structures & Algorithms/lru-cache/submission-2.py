class LRUCache:

    class Node: 
        def __init__(self,key = None,val=None,p=None,n=None):
            self.key = key
            self.val = val
            self.prev = p
            self.next = n

    def __init__(self, capacity: int):
        self.hashMap = {}
        self.least = self.Node()
        self.most = self.Node()
        self.most.prev = self.least
        self.least.next = self.most
        self.cap = capacity


    def get(self, key: int) -> int:
        if key in self.hashMap:
            node = self.hashMap[key]

            # nodes prev and next to each other
            node.next.prev = node.prev
            node.prev.next = node.next
            # nodes attachments
            node.next = self.most
            node.prev = self.most.prev
            # most recents attachments
            self.most.prev.next = node
            self.most.prev = node
            
            return node.val
        else:
            return -1


    def put(self, key: int, value: int) -> None:
        
        # updating
        if key in self.hashMap:
            
            node = self.hashMap[key]
            # nodes prev and next to each other
            node.next.prev = node.prev
            node.prev.next = node.next
            # nodes attachments
            node.next = self.most
            node.prev = self.most.prev
            # most recents attachments
            self.most.prev.next = node
            self.most.prev = node

            node.val = value
        
        # Adding
        elif len(self.hashMap) < self.cap:
            node = self.Node(key,value)
            # nodes attachments
            node.next = self.most
            node.prev = self.most.prev
            # most recents attachments
            self.most.prev.next = node
            self.most.prev = node

            self.hashMap[key] = node
        
        else:
            # Removing 
            rem = self.least.next
            self.least.next = self.least.next.next
            self.least.next.prev = self.least

            del self.hashMap[rem.key]
            
            # Adding
            
            node = self.Node(key,value)
            # nodes attachments
            node.next = self.most
            node.prev = self.most.prev
            # most recents attachments
            self.most.prev.next = node
            self.most.prev = node

            self.hashMap[key] = node






        
