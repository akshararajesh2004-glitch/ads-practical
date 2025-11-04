n = int(input("Enter number of activities: "))
start = list(map(int, input("Enter start times: ").split()))
finish = list(map(int, input("Enter finish times: ").split()))

activities = sorted(zip(start, finish), key=lambda x: x[1])
selected = []
end_time = 0

for s, f in activities:
    if s >= end_time:
        selected.append((s, f))
        end_time = f

print("Selected activities (start, finish):", selected)
