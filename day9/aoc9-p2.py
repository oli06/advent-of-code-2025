#well... there are probably better solutions 
with open("input.txt", "r") as f:
    total = 0

    line = f.readline()
    v = []
    
    while line:
        line = line.strip()
        parts = line.split(",")
        x = int(parts[0])
        y = int(parts[1])
            
        v.append((x,y))
        
        line = f.readline()
    
    for i in range(len(v)):
        c = v[i]
        x1 = c[0]
        y1 = c[1]
        for j in range(i+1, len(v)):
            c2 = v[j]
            x2 = c2[0]
            y2 = c2[1]
            size = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)
            if size > total:
                topLeft = None
                bottomRight = None
                if x1 <= x2 and y1 <= y2:
                    # a-----|
                    # ­|     |
                    # |-----b
                    topLeft = c
                    bottomRight = c2
                elif x1 <= x2 and y1 > y2:
                    # |-----b
                    # ­|     |
                    # a-----|
                    topLeft = (c[0], c2[1])
                    bottomRight = (c2[0], c[1])
                else:
                    if y1 <= y2:
                        # |-----a
                        # ­|     |
                        # b-----|
                        topLeft = (c2[0], c[1])
                        bottomRight = (c[0], c2[1])
                    else:
                        # b-----|
                        # ­|     |
                        # |-----a
                        topLeft = c2
                        bottomRight = c
                
                index = (i + 1) % len(v)
                prev = v[i]
                next = v[index]
                isValid = True
                while next != c:
                    nx = next[0]
                    ny = next[1]
                    if nx < bottomRight[0] and nx > topLeft[0] and ny > topLeft[1] and ny < bottomRight[1]: 
                        isValid = False
                        break
                    if nx > topLeft[0] and nx < bottomRight[0] and nx == prev[0]:
                        if ny < prev[1] and ny <= topLeft[1] and prev[1] >= bottomRight[1]:
                            #nach oben
                                isValid = False
                                break
                        elif ny >= bottomRight[1] and prev[1] <= topLeft[1]:
                            #nach unten
                                isValid = False
                                break
                    elif ny > topLeft[1] and ny < bottomRight[1]:
                        if nx < prev[0]:
                            #nach links
                            if nx <= topLeft[0] and prev[0] >= bottomRight[0]:
                                isValid = False
                                break
                        else:
                            #nach rechts
                            if nx >= bottomRight[0] and prev[0] <= topLeft[0]:
                                isValid = False
                                break
                    index = (index + 1) % len(v)
                    prev = next
                    next = v[index]
                if isValid:
                    total = size
    print(total)