import numpy as np
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import requests
from datetime import datetime
#Credit: https://orbital-mechanics.space/classical-orbital-elements/orbital-elements-and-the-state-vector.html

mu = 3.986e5

def Kepler(x,y,z,vx,vy,vz):
    #1: Radius and Velocity
    r_vec = np.array((x, y, z)) #km
    r = np.linalg.norm(r_vec)

    v_vec = np.array((vx, vy, vz)) #km/s
    v = np.linalg.norm(v_vec)
    v_r = np.dot(r_vec/r, v_vec)
    v_a = np.sqrt(v**2 - v_r**2)

    #2: Orbital Angular Momentum #kg m^2/s
    h_vec = np.cross(r_vec, v_vec) #MAKE AN ERROR CASE FOR IF R_VEC == V_VEC 
    h = np.linalg.norm(h_vec)

    #3: Inclination #degrees
    i = np.arccos(h_vec[2]/h)
    i = np.degrees(i)

    #4: Right Ascension of the Ascending Node (RAAN) [] #degrees
    K = np.array((0,0,1))
    N_vec = np.cross(K, h_vec)
    N = np.linalg.norm(N_vec)
    Omega = 2 * np.pi - np.arccos(N_vec[0]/N)
    Omega = np.degrees(Omega)

    #5: Eccentricity #dimensionless
    e_vec = (np.cross(v_vec, h_vec)/mu) - (r_vec/r)
    eccen = np.linalg.norm(e_vec)

    #6: Argument of Periapsis [] #degrees
    omega = 2 * np.pi - np.arccos(np.dot(N_vec, e_vec)/(N*eccen))
    omega = np.degrees(omega)

    #7: True Anomaly [] #degrees
    nu = np.arccos(np.dot(r_vec/r, e_vec/eccen))
    nu = np.degrees(nu)
    
    return r, v, v_r, v_a, h, i, Omega, eccen, omega, nu #Tuple

#Add in specific orbital energy
def OrbEnergy(radius, velocity):
    eps = (0.5)*(velocity**2) - (mu/radius)
    a = -mu/(2*eps) #Semi-Major Axis
    return eps, a


"""
#Convert Existing Files
times = []
epsList = []
with open("TestFile.txt","r") as file:
    #with open("TestCoords.txt", "w") as f:
    #   f.write("Epoch | Radius | Velocity | V.Radial | V.Azimuthal | OAM | Inclination | RAAN | Eccentricity | Periapsis | True Anomaly | Orbit Energy \n")
    for i in range(21):
        file.readline()
    for i in range(21,10102):
        parts = file.readline().split()

        #Extracting Coordinates
        float_list = [float(i) for i in parts[1:]]
        x, y, z, vx, vy, vz = float_list
        KepList = Kepler(x,y,z,vx,vy,vz)
        epsa = OrbEnergy(KepList[0],KepList[1])

        #Extracting Into List
        times.append(datetime.strptime(parts[0], "%Y-%m-%dT%H:%M:%S.%fZ"))
        epsList.append(epsa[0])

        #with open("TestCoords.txt","a") as f:
        #    coord = f"{parts[0]} | {KepList[0]} | {KepList[1]} | {KepList[2]} | {KepList[3]} | {KepList[4]} | {KepList[5]} | {KepList[6]} | {KepList[7]} | {KepList[8]} | {KepList[9]} | {epsa[0]} | {epsa[1]} \n" 
        #    f.write(coord)

# Make a plot

fig, ax = plt.subplots(figsize=(8,4), layout="constrained")
ax.plot(times,epsList)
plt.show()
"""