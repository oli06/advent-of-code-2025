with open("input.txt", "r") as f:
    total = 0

    line = f.readline()
    v = []
    
    while line:
        line = line.strip()
        parts = line.split(",")
        x = int(parts[0])
        y = int(parts[1])
        for c in v:
            x1 = c[0]
            y1 = c[1]
            size = (abs(x - x1) + 1) * (abs(y - y1) + 1)
            if size > total:
                total = size
        
        v.append((x,y))
        
        line = f.readline()

    print(total)