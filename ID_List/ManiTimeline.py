import json

#Variables
hourInitial = 11
name = f"SatIDs_{hourInitial}.jsonl"
equal = False
print("Start at 2")

with open(name, "r") as file:
    data = json.load(file)

#while equal != True:
    for i in range(hourInitial+1,48):
        test = f"SatIDs_{i}.jsonl"
        with open(test, "r") as file:
            datatest = json.load(file)
        if data == datatest:
            print(f"No change at {i}")
        else:
            print(f"Change at {i}")
            hourInitial = i
            break
name = f"SatIDs_{hourInitial}.jsonl"
with open(name,"r") as file:
    data = json.load(file)

"""
iniList = []
for sat_id in data:
    iniList.append(sat_id)
"""

for i in range(hourInitial+1,48):
    test = f"SatIDs_{i}.jsonl"
    with open(test, "r") as file:
            datatest = json.load(file)
    if data == datatest:
        print(f"No change at {i}")
    else:
        print(f"Change at {i}")
        hourFinal = i
        break
"""
finList = []
for sat_id in datatest:
    finList.append(sat_id)

for i in range(len(iniList)):
    if iniList[i] not in finList:
        print(f"{finList[i]} at position {i} is in finList, not iniList")
"""        
        
        
#Updates every 8 hours: 2 --> 11, 19, 27, 35, 43. I think 12:00AM