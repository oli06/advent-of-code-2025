with open("input.txt", "r") as f:
    line = f.readline()
    size = len(line.strip())
    total = 0
    while line:
        line = line.strip()
        #print(line)
        o = [0 in range(12)]
        max1 = int(line[0])
        max2 = 0
            
        for i in range(0, size-1):
            c = int(line[i])
            start = 0 if (i < 88) else (i - 88)
            for j in range(start, 12):
                if c > o[j]:
                    o[j]= c
                    o[j+1:] = [0] * (12 - (j+1)) #reset all others to 0
                    break

            # last = line[len(line)-1]
        
            # #print("index: " + str(len(line)-1) + " and value: " + last)
            # if int(last) > max2:
            #     max2 = last
            
        power = ''.join(o)
        print("joltage power: " + line + " with" + str(power))
        total = total + int(power)
        line = f.readline()
        
    print(total)