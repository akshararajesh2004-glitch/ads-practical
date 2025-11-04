import heapq

h = [7, 3, 17, 24, 10, 1, 5]
heapq.heapify(h)

def decrease_key(h, old, new):
    i = h.index(old)
    h[i] = new
    heapq.heapify(h)

def delete(h, val):
    h.remove(val)
    heapq.heapify(h)

print("Heap:", h)
decrease_key(h, 17, 2)
print("After decrease key:", h)
delete(h, 3)
print("After delete:", h)
