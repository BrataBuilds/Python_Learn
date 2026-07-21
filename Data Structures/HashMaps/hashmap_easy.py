"""
LC 706
Design a HashMap without using any built-in hash table libraries.
Implement the MyHashMap class:
    MyHashMap() initializes the object with an empty map.
    void put(int key, int value) inserts a (key, value) pair into the HashMap. If the key already exists in the map, update the corresponding value.
    int get(int key) returns the value to which the specified key is mapped, or -1 if this map contains no mapping for the key.
    void remove(key) removes the key and its corresponding value if the map contains the mapping for the key.
"""
class MyHashMap:

    def __init__(self):
        self.hashset = [-1] * 10 ** 6
        """Since we know the values of keys are in a certain constraint we can allocate a 
        large hashset and directly use the keys as index of the array. 
        This is the most basic implementation
        
        """
        """Incase of memory constraints: We will have to implement a hash function for indexing and instead of a single integer we need to store a 
        linked list with a key and value pair as a node"""

    def put(self, key: int, value: int) -> None:
        self.hashset[key-1] = value

    def get(self, key: int) -> int:
        return self.hashset[key-1]

    def remove(self, key: int) -> None:
        self.hashset[key-1] = -1


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)