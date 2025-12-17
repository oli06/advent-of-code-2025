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
    
    v.sort(key=lambda tup: (tup[0],tup[1]))

    vlen = len(v)
    i = 0
    c = v[i]
    while True: 
        if c is not None:
            if i+1 < vlen:
                cnext = v[i+1]
                if c[1] < cnext[0]:
                    total = total + (c[1] - c[0]) + 1
                    #print("adding: " + str(c[1]) + " -" +str(c[0]))
                    i = i+1
                    c = None
                    
                #i includes i+1 completly
                elif cnext[1] <= c[1]:
                    i = i+1
                else:
                    cl = list(c)
                    cl[1] = cnext[1]
                    c = tuple(cl)
                    i = i+1
            else:
                total = total + (c[1] - c[0]) + 1
                #print("adding: " + str(c[1]) + " -" +str(c[0]))
                break
        else:
            if i == vlen:
                break
            c = v[i]
    
    print(total)