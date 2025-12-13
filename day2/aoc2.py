
total = 0
mappedLength = {
    2: 11,
    4: 101,
    6: 1001,
    8: 10001,
    10: 100001,
    12: 1000001,
    14: 10000001,
}

with open("input.txt", "r") as f:
    fileContent = f.read()
    parts = fileContent.split(',')
    for part in parts:
        content = part.split('-')
        #print(content)
        start = content[0]
        end = int(content[1])
        current = int(start)
        #print("start" + str(start))
        #print("end" + str(end))
        while current <= end:
            length = len(str(current))
            if length % 2 == 1:
                current = 10**length #from e.g. 123 to 1000
            else:
                #print("current" + str(current) + " length " + str(length) + " mappedLength " + str(mappedLength[length]))
                rest = current % mappedLength[length]
                
                if rest == 0:
                    total = total + current
                    print(current)
                    current = current + mappedLength[length]
                else:
                    #next..
                    current = current + (mappedLength[length] - rest)
                    
    print(total)