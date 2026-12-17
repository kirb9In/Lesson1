def box(low, high):
    boxes = {}
    for i in range(low, high+1):
        s = sum(map(int, str(i)))
        boxes[s] = boxes.get(s, 0) + 1
    return max(boxes.values())

low_limit = int(input())
high_limit = int(input())

print(box(low_limit, high_limit))