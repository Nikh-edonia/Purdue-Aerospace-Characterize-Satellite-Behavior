import Keplerian
from datetime import datetime
import matplotlib.pyplot as plt

#info: https://space-safety.starlink.com/docs/space-safety-articles/constellation_altitudes/

times = []
epsList = []
smaList = []
velList = []
oamList = []
incList = []
raanList = []
eccenList = []
periList = []
anomList = []

times2 = []
epsList2 = []
smaList2 = []
velList2 = []
oamList2 = []
incList2 = []
raanList2 = []
eccenList2 = []
periList2 = []
anomList2 = []

with open("Sat1008.txt", "r") as file:
    for i in range(21):
        file.readline()
    for i in range(21,10102):
        parts = file.readline().split()

        floatList = [float(i) for i in parts[1:]]
        x, y, z, vx, vy, vz = floatList
        KepList = Keplerian.Kepler(x,y,z,vx,vy,vz) #r, v, v_r, v_a, h, i, Omega, eccen, omega, nu
        epsa = Keplerian.OrbEnergy(KepList[0], KepList[1])

        times.append(datetime.strptime(parts[0], "%Y-%m-%dT%H:%M:%S.%fZ"))
        epsList.append(epsa[0])
        smaList.append(epsa[1])
        velList.append(KepList[1])
        oamList.append(KepList[4])
        incList.append(KepList[5])
        raanList.append(KepList[6])
        eccenList.append(KepList[7])
        periList.append(KepList[8])
        anomList.append(KepList[9])

with open("Sat1246.txt", "r") as file:
    for i in range(21):
        file.readline()
    for i in range(21,10102):
        parts = file.readline().split()

        floatList = [float(i) for i in parts[1:]]
        x, y, z, vx, vy, vz = floatList
        KepList = Keplerian.Kepler(x,y,z,vx,vy,vz) #r, v, v_r, v_a, h, i, Omega, eccen, omega, nu
        epsa = Keplerian.OrbEnergy(KepList[0], KepList[1])

        times2.append(datetime.strptime(parts[0], "%Y-%m-%dT%H:%M:%S.%fZ"))
        epsList2.append(epsa[0])
        smaList2.append(epsa[1])
        velList2.append(KepList[1])
        oamList2.append(KepList[4])
        incList2.append(KepList[5])
        raanList2.append(KepList[6])
        eccenList2.append(KepList[7])
        periList2.append(KepList[8])
        anomList2.append(KepList[9])

#Making Graphs

def plotCompare(title, x1, x2, y1, y2, graph1, graph2):
    fig, ax = plt.subplots(ncols=2,figsize=(10,4))

    fig.suptitle(title)
    ax[0].plot(x1, y1)
    ax[0].set_title(graph1)
    ax[1].plot(x2,y2, color = "#6A0CC2")
    ax[1].set_title(graph2)
    plt.show()

#plotCompare("Orbital Energy [J] over Time", times, times2, epsList, epsList2, "Sat1008", "Sat1246")
plotCompare("SemiMajor Axis [km] over Time", times, times2, smaList, smaList2, "Sat1008", "Sat1246")
#plotCompare("Velocity [km/s] over Time", times, times2, velList, velList2, "Sat1008", "Sat1246")
#plotCompare("Angular Momentum [J*s] over Time", times, times2, oamList, oamList2, "Sat1008", "Sat1246")
#plotCompare("Inclination [deg] over Time", times, times2, incList, incList2, "Sat1008", "Sat1246")
#plotCompare("RAAN [deg] over Time", times, times2, raanList, raanList2, "Sat1008", "Sat1246")
#plotCompare("Eccentricity over Time", times, times2, eccenList, eccenList2, "Sat1008", "Sat1246")
#plotCompare("Periapsis [deg] over Time", times, times2, periList, periList2, "Sat1008", "Sat1246")
#plotCompare("True Anomaly [deg] over Time", times, times2, anomList, anomList2, "Sat1008", "Sat1246")