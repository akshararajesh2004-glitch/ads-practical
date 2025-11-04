class FibHeap:
    def __init__(self):
        self.h = []

    def insert(self, key):
        self.h.append(key)

    def find_min(self):
        return min(self.h) if self.h else None

    def extract_min(self):
        if not self.h:
            return None
        m = min(self.h)
        self.h.remove(m)
        return m


fh = FibHeap()

n = int(input("Enter number of elements to insert: "))
for i in range(n):
    val = int(input(f"Enter element {i+1}: "))
    fh.insert(val)

print("Min element:", fh.find_min())
print("Extracted min:", fh.extract_min())
print("New min after extraction:", fh.find_min())
