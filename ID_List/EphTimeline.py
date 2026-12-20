import json

hour = 0

with open("ephList.jsonl", "r") as file:
    data = json.load(file)


for i in range(10):
    name = f"{data[i]}_Hour0.txt"
    print(f"Satellite {data[i]}")
    with open(name, "r") as file:
        temp = file.read()

    time = 0
    
    for j in range(1,24):
        test1 = f"{data[i]}_Hour{j}.txt"
        with open(test1, "r") as file:
            test1Content = file.read()
        if (test1Content != temp) and (time == 0):
            print(f"Change at hour {j}")
            temp = test1Content
        #elif (test1Content != temp) and (time == 1):
        #   print(f"Next change at hour {j}")
        #  break
        else:
            print(f"No change at hour {j}")
            continue

#Seems more like update is missed every 3-5 hours, usually every 4