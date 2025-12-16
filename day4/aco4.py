import copy

def line_to_number(line: str):
    return list(map(lambda x: 0 if x == '.' else 1, line))

with open("input.txt", "r") as f:
    line = f.readline()
    size = len(line.strip())
    total = 0
    v = []
    v.append([0 for x in range(size+2)])

    while line:
        line = line.strip()
        line = line_to_number(line)
        line.append(0)
        line.insert(0, 0)
    
        v.append(line)

        line = f.readline()
    
    v.append([0 for x in range(size+2)])

    removed = [(0,0)]
    while len(removed) > 0:
        for j, i in removed:
            v[j][i] = 0
        
        removed = []
        
        for j in range(1, len(v)-1):
            for i in range(1,len(v[0])-1):
                if v[j][i] != 0:
                    sum = v[j-1][i-1] + v[j-1][i] + v[j-1][i+1] + v[j][i-1] + v[j][i+1] + v[j+1][i-1] + v[j+1][i] + v[j+1][i+1]
                    if sum < 4:
                        #print(f"{j} {i} sum {sum}")
                        total = total+1
                        removed.append((j,i))
                
                
    
    #print(v)
    
    print(total)