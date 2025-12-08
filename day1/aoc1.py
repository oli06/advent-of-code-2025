#aoc day 1
import math

dial = 50
wieOftKamDieNull = 0
isNull = False
with open("input.txt", "r") as f:
    for line in f:
        zeileninhalt = line.strip()
        value = int(zeileninhalt[1:])
        pDial = dial
        if value == 0:
            continue
        
        if zeileninhalt[0] == "R":
            dial = dial + (value % 100)
        else:
            dial = dial - (value % 100)
        
        dialSave = dial
        count = 0
        diff = value % 100
        if dial < 0:
            # count = math.floor(abs(dial) / 100)
            dial = (100 - (abs(dial) % 100)) % 100
            # if pDial != 0 and pDial - diff < 0:
            if pDial != 0:
                wieOftKamDieNull = wieOftKamDieNull + 1
        elif dial > 99:
            # count = math.floor(dial / 100)
            dial = dial % 100
            # if pDial != 0 and pDial + diff > 99:
            if pDial != 0:
                wieOftKamDieNull = wieOftKamDieNull + 1
        elif dial == 0:
            wieOftKamDieNull = wieOftKamDieNull + 1

        count = math.floor((value - diff) / 100)
        wieOftKamDieNull = wieOftKamDieNull + count
        
        print("" + str(dialSave) + " -> " + str(dial))
        # if dial == 0:
        #     wieOftKamDieNull = wieOftKamDieNull + 1
        
print(wieOftKamDieNull)