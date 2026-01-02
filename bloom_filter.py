from bitarray import bitarray
import mmh3

class BloomFilter:
    def __init__(self, size=5000, hash_count=7):
        self.size = size
        self.hash_count = hash_count
        self.bit_array = bitarray(size)
        self.bit_array.setall(0)

    def add(self, url):
        for i in range(self.hash_count):
            index = mmh3.hash(url, i) % self.size
            self.bit_array[index] = 1

    def check(self, url):
        for i in range(self.hash_count):
            index = mmh3.hash(url, i) % self.size
            if self.bit_array[index] == 0:
                return False
        return True
