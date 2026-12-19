import requests
import json
import time

#Define arrays
mani_str_array = []
SatID = []
hours = 0

def ManiHour(hours):
    #Clear arrays
    mani_str_array = []
    SatID = []

    #Make GET request
    mani = requests.get("https://api.starlink.com/public-files/ephemerides/MANIFEST.txt")
    if mani.status_code == 200:
        mani_str_array = mani.text.splitlines()
    else:
        print("Failed")

    #Extract integer array
    for mstr in mani_str_array:
            a = mstr.index("-")
            mstr = mstr[a+1:]
            b = mstr.index("_")
            mstr = mstr[:b]
    
            mint = int(mstr)
            SatID.append(mint)

    length = len(SatID)

    #Make Json file
    jsonName = f"SatIDs_{hours}.jsonl"
    with open(jsonName, 'w') as final:
         json.dump(SatID, final)
         final.write('\n')
         json.dump(length,final)

while hours < 24:
     ManiHour(hours)
     hours +=1
     time.sleep(3600)