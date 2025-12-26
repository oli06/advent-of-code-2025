import math

def dist(a, b) -> float:
    return math.sqrt((b[0]-a[0])**2 + (b[1] - a[1])**2 + (b[2] - a[2])**2)


with open("input.txt", "r") as f:
    items = 1000
    line = f.readline()
    size = len(line.strip())
    total = 0
    v = []

    index = 0
    while line:
        line = line.strip()
        parts = line.split(",")
        x = int(parts[0])
        y = int(parts[1])
        z = int(parts[2])
        v.append((index, (x,y,z)))
        
        index = index + 1
        line = f.readline()

    o = []
    for i in range(len(v)):
        for j in range(i+1, len(v)):
            diff = dist(v[i][1], v[j][1])
            o.append((i, j, diff))

    o.sort(key=lambda x: x[2])

    x = [i for i in range(items)]
    for i in range(items):
        curr = o[i]
        a = curr[0]
        b = curr[1]
        a_start = x[a]
        b_start = x[b]
        next = x[a_start]
        prev = a_start
        comp = False
        #complete round trip
        while next != a_start:
            if next == b_start:
                comp = True
                break #already a graph
        
            prev = next
            next = x[next]
            
        if not comp:
            #print(f"setting x[a] = b, {x[a]} = {b}")
            prev = x[a]
            x[a] = b
        
            #complete round trip
            next = x[b]
            prev2 = b
            while next != prev2:
                if next == b:
                    
                    break #already a graph
            
                prev2 = next
                next = x[next]
            
            x[prev2] = prev

    sizes = []
    for i in range(items):
        prev = i
        next = x[i]
        count = 1
        ignore = False
        while next != prev:
        #next > 1: if a smaller number is referenced, it is already traversed (starting at that smaller number or an even smaller one that is part of the chain/graph)
            if next <= i:
                ignore = True
                break
            count = count+1
            next = x[next]
        
        if not ignore:
            sizes.append(count)
        
    sizes.sort(reverse=True)
    print(sizes[0] * sizes[1] * sizes[2])