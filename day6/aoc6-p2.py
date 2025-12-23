
import functools

with open("input.txt", "r") as f:
    line = f.readline()
    total = 0
    v = []
    blocks = []
    uninitialized = True
    while line:
        v.append(line)
        if line[0] == '+' or line[0] == '*':
            break
        
        line = f.readline()
    

    i = len(line)-1
    words = []
    print(v)
    while i >= 0:
        x = ""
        for j in range(len(v)):
            c = v[j][i]

            if c == "*" or c == "+":
                if x != "":
                    words.append(int(x))
                # end of current addition/multi 
                i = i-1
                if c == "*":
                    sum = functools.reduce(lambda x,y: x*y, words)
                    total = total + sum
                else:
                    sum = functools.reduce(lambda x,y: x+y, words)
                    total = total + sum
                words = []
                x = ""
                break
            elif c != " ":
                x = x+c
        
        if x != "":
            words.append(int(x))
            
        i = i - 1
    
    
    print(total)