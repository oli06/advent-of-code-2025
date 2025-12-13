
total = 0


with open("input.txt", "r") as f:
    fileContent = f.read()
    parts = fileContent.split(',')
    for part in parts:
        content = part.split('-')
        start = content[0]
        end = int(content[1])
        current = int(start)
        while current <= end:
            match = False
            s = str(current)
            length = len(s)
            
            if length == 10:
                if s[:5] == s[5:]:
                    match = True
                elif s[:2] == s[2:4] and s[2:4] == s[4:6] and s[4:6] == s[6:8] and s[6:8] == s[8:]:
                    match = True
            elif length == 9:
                match = (s[:3] == s[3:6]) and (s[3:6] == s[6:])
            elif length == 8:
                match = (s[:4] == s[4:]) or (s[:2] == s[2:4] and s[2:4] == s[4:6] and s[4:6] == s[6:8])
            elif length == 7:
                match = s[0] == s[1] and s[1] == s[2] and s[2] == s[3] and s[3] == s[4] and s[4] == s[5] and s[5] == s[6]
            elif length == 5:
                match = s[0] == s[1] and s[1] == s[2] and s[2] == s[3] and s[3] == s[4]
            elif length == 3:
                match = s[0] == s[1] and s[1] == s[2]
            elif length == 2:
                match = s[0] == s[1]
            elif length == 6:
                match = (s[:3] == s[3:]) or (s[:2] == s[2:4] and s[2:4] == s[4:6])
            elif length == 4:
                match = s[:2] == s[2:]
            
                
            if match:
                print(current)
                total = total + current
                
                
            current = current + 1
                    
    print(total)