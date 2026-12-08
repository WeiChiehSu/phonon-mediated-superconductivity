# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 11:21:39 2026

@author: user
"""

import numpy
import matplotlib.pyplot

file_title = "6Nb"
Broadening_value = "0.0120"
file = open(f"{file_title}.freq","r")
Ry_to_meV = 13.605691930242388 * 1000;
meV_to_1_over_cm = 109737.3157 / Ry_to_meV;
labels = [r"$\Gamma$", "M", "K", r"$\Gamma$"]
hs = 4
save_data_name = "6NB111"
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
# get epc 
file_gam = open("gam.lines","r")
data_gam = file_gam.readlines()
file_gam.close()
epc = []
for i in range(len(data_gam)):
    if f"Broadening   {Broadening_value}" in data_gam[i]:
        nband_index = 0
        epc_index = i + 1
        while nband_index < kpoint_numbers:
            epc_wait = []
            i_e = 0
            while len(epc_wait) < band_numbers:
                epc_o = data_gam[epc_index+1+i_e]
                i_e = i_e + 1
                epc_stop = epc_o.strip().split()
                for z in range(len(epc_stop)):
                    epc_all = float(epc_stop[z])
                    epc_wait.append(epc_all)
            epc.append(epc_wait)
            nband_index = nband_index + 1
            epc_index = epc_index + 1 + i_e 
# get numpy
kpoint_calculate = numpy.array(kpoint)
band_calculate = numpy.array(band)/meV_to_1_over_cm; #(mev)
epc_o = numpy.array(epc)
# total linewidth at each q-point
epc_total = []
for q in range(len(epc_o)):
    epc_total_wait = []
    epc_band = epc_o[q]
    total_epc = 0
    for h in range(len(epc_band)):
        total_epc = total_epc + epc_band[h]
#       epc_total_wait.append(total_epc)
    epc_total.append(total_epc)
#########################################
# phonon frequency (THz)
band_THz = numpy.array(band) * 0.0299792458
G_mode = numpy.zeros(band_THz.shape)
condition = band_THz > 0.001
G_mode[condition] = (epc_o[condition] / band_THz[condition])
# G at each q-point
G_q = numpy.sum(G_mode, axis=1)
# sum over all q-points
G_sum = numpy.sum(G_q)
G_sum_per_atom = numpy.sum(G_q)/(band_numbers / 3)
# average over sampled q-points
G_average = numpy.mean(G_q)
# average over atom
G_average_per_atom = G_average / (band_numbers / 3)
excluded_modes = numpy.sum(~condition, axis=1)
print("excluded_modes :",excluded_modes)
print("G sum:", G_sum)
print("G sum per atom:", G_sum_per_atom)
print("G average:", G_average)
print("G average per atom:", G_average_per_atom)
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
matplotlib.pyplot.plot(k_path_index, G_q/(band_numbers / 3),color="black",linewidth=1)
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
matplotlib.pyplot.ylim(0, numpy.max(G_q)/(band_numbers/3)+0.001)
matplotlib.pyplot.xlabel("High-symmetry points")
matplotlib.pyplot.ylabel(r"$G(q)=\sum_\nu \gamma_{q\nu}/\omega_{q\nu}$")
matplotlib.pyplot.title(f"Fermi-surface-weighted G(q) of {file_title}")
matplotlib.pyplot.savefig(f"{file_title}_G_q.png", dpi=300)
    
numpy.savez(f"{save_data_name}_scatter_strength_data.npz",k_path=k_path_index,G_q=G_q/(band_numbers / 3),labels=labels,hp_position=hp_position,G_sum_per_atom=G_sum_per_atom,G_average_per_atom=G_average_per_atom)    
    
    
    
    
    
    