# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 11:21:39 2026

@author: user
"""

import numpy
import matplotlib.pyplot

file_title = "V"
file = open(f"{file_title}.freq","r")
Ry_to_meV = 13.605691930242388 * 1000;
meV_to_1_over_cm = 109737.3157 / Ry_to_meV;
labels = [r"$\Gamma$", "H", "P", r"$\Gamma$","N"]
hs = 5
save_data_name = "V61872"
# get nbnd and nks
nbnd_nks = file.readline()
nbnd_nks_number = nbnd_nks.strip().split()
nbnd_number = nbnd_nks_number[2].split(",")
band_numbers = int(nbnd_number[0]) # nbnd
kpoint_numbers = int(nbnd_nks_number[4]) # nks
# get kpoint and band
data = file.readlines()
file.close()
# get kpoint and band
kpoint = []
band = []
i = 0
while i < len(data):
    kp_wait =[]
    nb_wait = []
    # get kpoint
    kp_o = data[i]
    kp = kp_o.strip().split()
    for j in range(len(kp)):
        kp_all = float(kp[j])
        kp_wait.append(kp_all)
    # get band
    i_b = 0
    while len(nb_wait) < band_numbers:
        band_o = data[i+1+i_b]
        i_b = i_b + 1
        band_stop = band_o.strip().split()
        for j in range(len(band_stop)):
            band_all = float(band_stop[j])
            nb_wait.append(band_all)           
    kpoint.append(kp_wait)
    band.append(nb_wait)
    i = i + 1 + i_b
# get numpy
kpoint_calculate = numpy.array(kpoint)
band_calculate = numpy.array(band)/meV_to_1_over_cm; #(mev)
# get path
k_path=[0.0]
path_length = 0.0
for i in range(kpoint_numbers-1):
    length = numpy.sqrt((numpy.abs(kpoint_calculate[i,0]-kpoint_calculate[i+1,0]))**2 + (numpy.abs(kpoint_calculate[i,1]-kpoint_calculate[i+1,1]))**2 + (numpy.abs(kpoint_calculate[i,2]-kpoint_calculate[i+1,2]))**2)
    path_length = path_length + length
    k_path.append(path_length)
k_path_index = numpy.array(k_path)
# plot
matplotlib.pyplot.figure(figsize=(8,6))
for i in range(band_numbers):
    matplotlib.pyplot.plot(k_path_index, band_calculate[:,i],color="black",linewidth=2)
matplotlib.pyplot.axhline(y=0,color="black",linestyle="--")
# plot High-symmetry points
hk = int((kpoint_numbers-1)/(hs-1))
hp = []
for i in range(hs):
    dis = hk*(i)
    hp.append(dis)
hp_index = numpy.array(hp)
hp_position = k_path_index[hp_index]
for i in range(hs-1):
    matplotlib.pyplot.axvline(x=hp_position[i],color="black",linestyle="-")
matplotlib.pyplot.xlim(hp_position[0],hp_position[-1])
matplotlib.pyplot.xticks(hp_position,labels)
matplotlib.pyplot.ylim(-0.1, 35)
matplotlib.pyplot.xlabel("High-symmetry points")
matplotlib.pyplot.ylabel("Frequency (meV)")
matplotlib.pyplot.title(f"{file_title} Phonon Dispersion")
matplotlib.pyplot.savefig(f"{file_title}_phonon band.png", dpi=300)
#save data
numpy.savez(f"{save_data_name}_phonon_band_data.npz",k_path=k_path_index,band=band_calculate,labels=labels,hp_position=hp_position)    
    
    
    
    
    
    
    