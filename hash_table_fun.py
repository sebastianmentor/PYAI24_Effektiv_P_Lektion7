from dataclasses import dataclass
from typing import Any

ops = {
    0: lambda x,y : x + y,
    1: lambda x,y : y - x,
    2: lambda x,y : x * y
}

def my_hash(key:str|int) -> int:
    if isinstance(key, int):
        return key
    
    hash_value = 0

    for inc, char in enumerate(key):
        hash_value = ops[inc % 3](hash_value, ord(char))

    return hash_value


@dataclass
class HashItem:
    key: str|int
    data: Any


class HashTable:

    def __init__(self):
        self.size = 5
        self.table: list[list[HashItem]] = [[] for _ in range(self.size)]
        self.loadfactor = 0.75
        self.current = 0

    def __len__(self) -> int:
        return self.current

    def _grow_table(self) -> None:
        self.size *= 2
        self.current = 0

        current_table = self.table
        self.table = [[] for _ in range(self.size)]

        for bucket in current_table:
            for ht in bucket:
                self.append(key=ht.key, data=ht.data)


    def append(self, key, data):
        hash_item = HashItem(key=key, data=data)

        _hash = my_hash(key) % self.size

        self.table[_hash].append(hash_item)
        self.current += 1

        if self.load():
            self._grow_table()

    def load(self) -> bool:
        return (self.current / self.size) > self.loadfactor 

    def get_item(self, key) -> HashItem|None:
        
        _hash = my_hash(key) % self.size

        bucket = self.table[_hash]
        for hash_item in bucket:
            if hash_item.key == key: 
                return hash_item
        
        return None
    
    def print_hashtable(self) -> None:
        for index, l in enumerate(self.table):
            print(index)
            for hash_item in l:
                print(f"\t{hash_item}")

    


h_t = HashTable()
h_t.append("abc", "1")
h_t.append("bca", "2")
h_t.append("hej", "4")


h_t.append("hej3", "4")
h_t.append("hej234", "4")
h_t.append("hejsdf", "4")
print(f"{len(h_t)=}")
print(h_t.print_hashtable())
h_t.append("hejqwer", "4")
print(h_t.print_hashtable())

print(h_t.get_item("abc"))
print(h_t.get_item("cba"))
print(h_t.get_item("hej"))

    
