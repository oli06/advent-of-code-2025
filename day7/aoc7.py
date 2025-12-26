with open("input.txt", "r") as f:
    line = f.readline()
    size = len(line.strip())
    total = 0
    pLine = list(line)

    while line:
        line = line.strip()
        line = list(line)
        print(f"input: {line}")
        for i in range(len(line)):
            c = line[i]
            if c == 'S':
                line[i] = '1'
            elif pLine[i] == '1':
                if c == '^':
                    total = total + 1
                    line[i-1] = '1'
                    if (i+1) < len(line) -1:
                        line[i+1] = '1'
                else:
                    line[i] = '1'
                
        
        print(f"out: {line}")

        pLine = line
        line = f.readline()
    
    print(total)