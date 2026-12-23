class MyHashMap:

    def __init__(self):
        self.key = [False] * 1000001
        self.value = [-1] * 1000001

    def put(self, key: int, value: int) -> None:
        if not self.key[key]:
            self.key[key] = True
        self.value[key] = value

    def get(self, key: int) -> int:
        return self.value[key]

    def remove(self, key: int) -> None:
        if self.key[key]:
            self.key[key] = False
            self.value[key] = -1


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)