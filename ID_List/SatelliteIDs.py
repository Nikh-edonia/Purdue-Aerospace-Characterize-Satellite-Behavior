import requests
import json

#Make GET request
mani = requests.get("https://api.starlink.com/public-files/ephemerides/MANIFEST.txt")

#Check for response received
print(mani)

#Make string array
if mani.status_code == 200:
    mani_str_array = mani.text.splitlines()
    #print(mani_str_array[:5])
else:
    print("Failed")

#Make int array
SatID = []

for str in mani_str_array:
   a = str.index("-")
   str = str[a+1:]
   b = str.index("_")
   str = str[:b]

   mint = int(str)
   SatID.append(mint)

#print(SatID)

#Make Json file
with open('SatIDs.json', 'w') as final:
    json.dump(SatID, final)