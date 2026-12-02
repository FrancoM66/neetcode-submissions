class LRUCache:

    def __init__(self, capacity: int):
        #we are going to utilize and array to hold a tuple value
        self.cap = capacity
        self.cache = []

    def get(self, key: int) -> int:
        #we have to iterate and check if the key exists in our tuple

        for i in range(len(self.cache)):
            if key == self.cache[i][0]:
                temp = self.cache.pop(i)
                self.cache.append(temp)
                return temp[1]
        
        return -1

    def put(self, key: int, value: int) -> None:

        #update value
        for i in range(len(self.cache)):
            if key == self.cache[i][0]:
                temp = self.cache.pop(i)
                temp[1] = value
                self.cache.append(temp)
                return
        
        #if value exceeds cap pop
        if self.cap == len(self.cache):
            self.cache.pop(0)
        #add value
        self.cache.append([key, value])