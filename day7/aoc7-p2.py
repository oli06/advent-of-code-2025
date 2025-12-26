with open("input.txt", "r") as f:
    line = f.readline()
    size = len(line.strip())
    total = 0
    pLine = list(line)
    v = []
    
    while line:
        line = line.strip()
        v.append(list(line))
        line = f.readline()
    
    index = len(v)-2
    while index > 0:
        line = v[index]
        for i in range(len(line)):
            c = line[i]
            if c == '^':
                if v[index-1][i] != '^':
                    left = line[i-1]
                    right = line[i+1]
                    
                    left_int = 1 if left == '.' else int(left)
                    right_int = 1 if right == '.' else int(right)
                    sum = left_int + right_int
                    v[index-1][i] = sum
            elif c != '.':
                #number - move it up a layer
                if v[index-1][i] == 'S':
                    print(c)
                    exit()
                elif v[index-1][i] != '^':
                    v[index-1][i] = c
        
        print(f"{v[index-1]}")
        index = index-1