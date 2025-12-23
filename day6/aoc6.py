import re

with open("input.txt", "r") as f:
    line = f.readline()
    size = len(line.strip())
    total = 0
    v = []
    uninitialized = True
    while line:
        line = line.strip()
        x = re.sub(r'\s+', " ", line)
        parts = x.split(" ")
        if uninitialized:
            uninitialized = False
            v = [0 if i % 2 == 0 else 1 for i in range(len(parts) * 2)]
        
        print(parts)
        print(v)
        #unsafe...
        
        if parts[0] == '+' or parts[0] == '*':
            
            for i in range(len(parts)):
                c = parts[i]
                if c == '+':
                    total = total + v[i*2]
                else:
                    total = total + v[i*2+1]
            
            break
            
        for i in range(len(parts)):
            c = parts[i]
            v[i*2] = v[i*2] + int(c)
            v[i*2+1] = v[i*2+1] * int(c)
            
        
        line = f.readline()
    
    
    print(total)