with open("input.txt", "r") as f:
    line = f.readline()
    size = len(line.strip())
    total = 0
    v = []

    while line:
        line = line.strip()
        if line == '':
            break
        
        parts = line.split('-')
        start = int(parts[0])
        end = int(parts[1])
        
        v.append((start, end))
        
        line = f.readline()
    
    print(v)
    v.sort(key=lambda tup: tup[0])
    print(v)
    
    line = f.readline()
    o = []
    while line:
        line = line.strip()
        
        o.append(int(line))
        line = f.readline()
    o.sort()
    
    index = 0
    for i in o:
        for j in range(index, len(v)):
            t = v[j]
            if t[0] <= i and t[1] >= i:
                total = total+1
                index = j
                break
            elif t[0] > i:
                index = j
                break
            elif t[1] < i:
                continue
            else:
                index = j
                break
            
    
    
    print(total)