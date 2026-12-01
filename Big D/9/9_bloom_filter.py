size = 10
bit_array = [0] * size

def hash1(item):
    return sum(ord(c) for c in item) % size

def hash2(item):
    return sum(ord(c) * 2 for c in item) % size

def insert(item):
    bit_array[hash1(item)] = 1
    bit_array[hash2(item)] = 1

# Check whether an element exists
def search(item):
    return bit_array[hash1(item)] == 1 and bit_array[hash2(item)] == 1

# Insert elements
insert("apple")
insert("banana")
insert("mango")
print("Bit Array:", bit_array)

# Test membership
print("Apple:", search("apple"))
print("Banana:", search("banana"))
print("Orange:", search("orange"))
