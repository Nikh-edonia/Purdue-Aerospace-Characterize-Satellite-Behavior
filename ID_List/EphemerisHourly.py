import requests
import json
import time

#Convert json ids into urls
with open("SatIDs.json", "r") as file:
    data = json.load(file)

    #Template: https://api.starlink.com/public-files/ephemerides/STARLINK-30300.txt
urlStart = "https://api.starlink.com/public-files/ephemerides/STARLINK-"
urlList = []
for sat_id in data:
    url = f"{urlStart}{sat_id}.txt"
    urlList.append(url)

#Download subset url data hourly
hours = 0
def EphHour(hours):
    for url in range(10):
        download = requests.get(urlList[url])
        if download.status_code == 200:
            fileName = f"{data[url]}_Hour{hours}.txt"
            with open(fileName,"w") as file:
                file.write(download.text)
        else:
            print(f"Failed request for {data[url]} at Hour {hours}")

while hours < 24:
    EphHour(hours)
    hours +=1
    time.sleep(3600)
