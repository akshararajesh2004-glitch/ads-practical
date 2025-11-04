t = []
def print_tree(tree, index=0, level=0):
    if index < len(tree):
        val, color = tree[index]
        right = 2 * index + 2
        left = 2 * index + 1

        # print right subtree first
        print_tree(tree, right, level + 1)
        # print current node
        print('    ' * level + f"{val}({color})")
        # print left subtree
        print_tree(tree, left, level + 1)

while True:
    c = input("1-Insert 2-Show 3-Exit: ")
    
    if c == '1':
        val = int(input("Val: "))
        color = 'R' if len(t) % 2 else 'B'
        t.append((val, color))
    elif c == '2':
        if t:
            print_tree(t)
        else:
            print("Tree is empty.")
    elif c == '3':
        break
    else:
        print("Invalid choice.")
