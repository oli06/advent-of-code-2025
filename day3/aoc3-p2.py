with open("input.txt", "r") as f:
    line = f.readline()
    size = len(line.strip())
    #print("size" + str(size))
    total = 0
    while line:
        line = line.strip()
        o = [0] * 12
            
        for i in range(0, size):
            c = int(line[i])
            start = 0 if i <= (size-12) else i - (size-12)
            for j in range(start, 12):
                if c > o[j]:
                    o[j]= c
                    o[j+1:] = [0] * (12 - (j+1)) #reset all others to 0
                    break
            
        power = ''.join(map(str,o))
        #print("joltage power: " + line + " with" + str(power))
        total = total + int(power)
        line = f.readline()
        
    print(total)