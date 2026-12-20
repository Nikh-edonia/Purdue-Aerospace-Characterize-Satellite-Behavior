import requests

download = requests.get("https://starlink.com/public-files/ephemerides/STARLINK-1246.txt")
with open("Sat1246_11_17.txt","w") as file:
    file.write(download.text)
