# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 15:24:39 2026

@author: user
"""

import numpy
import matplotlib.pyplot

material = "6Nb"
file_save_name = "6Nb(111)"
Broadening_value = "0.0120"
file = open(f"{material}.freq","r")
Ry_to_meV = 13.605691930242388 * 1000;
meV_to_1_over_cm = 109737.3157 / Ry_to_meV;
choose_limit = 0.02
choose_y_limit = 1
#############################################phonon abd################
labels = [r"$\Gamma$", "M", "K", r"$\Gamma$"]
hs = 4
atom_number = 6
Broadening = 0.0120
ndos = 200
Broadening_different = 0.0020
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
# strength
gamma_min = numpy.min(epc_o); gamma_max = numpy.max(epc_o)
# get path
k_path=[0.0]
path_length = 0.0
for i in range(kpoint_numbers-1):
    length = numpy.sqrt((numpy.abs(kpoint_calculate[i,0]-kpoint_calculate[i+1,0]))**2 + (numpy.abs(kpoint_calculate[i,1]-kpoint_calculate[i+1,1]))**2 + (numpy.abs(kpoint_calculate[i,2]-kpoint_calculate[i+1,2]))**2)
    path_length = path_length + length
    k_path.append(path_length)
k_path_index = numpy.array(k_path)
####################################################phonon dos
# get energy_range and total_dos
band_numbers = atom_number*3
data = numpy.loadtxt(f"{material}.dos",skiprows=1)
dos_energy_range = data[:,0]/meV_to_1_over_cm; #(mev)
total_dos = data[:,1]*meV_to_1_over_cm / atom_number
# get pdos
pdos = []
n = 0
while n < atom_number:
    pdos_wait = data[:,2+n]*meV_to_1_over_cm / atom_number
    pdos.append(pdos_wait)
    n = n + 1
#####################################a2f#######
# get energy_range and total_a2f
a2f_number = int(Broadening/Broadening_different)
data = numpy.loadtxt(f"a2F.dos{a2f_number}",skiprows=5,max_rows=ndos)
energy_range = data[:,0]*Ry_to_meV; #(mev)
total_a2f = data[:,1]
# get total a2f value
d_energy = numpy.abs(energy_range[1] - energy_range[0])
a2f_vaule = []
a2f_o = 0
for i in range(len(total_a2f)):
    a2f_o = a2f_o + 2*total_a2f[i]/energy_range[i]*d_energy 
    a2f_vaule.append(a2f_o)
###################### plot band
matplotlib.pyplot.figure(figsize=(14,7))
gs = matplotlib.pyplot.GridSpec(1, 3, width_ratios=[2,1,1])
matplotlib.pyplot.subplot(gs[0])
matplotlib.pyplot.subplot(1,3,1)
for i in range(band_numbers):
    matplotlib.pyplot.plot(k_path_index, band_calculate[:,i],color="black",linewidth=1)
    sc = matplotlib.pyplot.scatter(k_path_index, band_calculate[:,i],c=epc_o[:,i],cmap="jet",s=8,vmin=gamma_min,vmax=gamma_max,edgecolors="none",zorder=2)
matplotlib.pyplot.colorbar(sc, label="Phonon linewidth (THz)")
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
matplotlib.pyplot.ylim(0, dos_energy_range[-1]+1)
matplotlib.pyplot.xlabel("High-symmetry points")
matplotlib.pyplot.ylabel("Frequency (meV)")
matplotlib.pyplot.title("Linewidth-projected phonon dispersion")
############################################ plot dos
matplotlib.pyplot.subplot(gs[1])
matplotlib.pyplot.subplot(1,3,2)
# plot total
matplotlib.pyplot.plot(total_dos,dos_energy_range,label="total dos",color="black",linewidth=2)
# plot pdos
label_index = numpy.arange(1,atom_number+1,choose_y_limit)
color_index = numpy.linspace(0, 1, atom_number)
color_map = matplotlib.pyplot.get_cmap("rainbow")
color_index_numbers = color_map(color_index)
for i in range(atom_number):
    matplotlib.pyplot.plot(pdos[i],dos_energy_range,label=f"atom {label_index[i]}",color=color_index_numbers[i],linewidth=1.5)
#plot range
matplotlib.pyplot.ylim(0, dos_energy_range[-1]+choose_y_limit)
matplotlib.pyplot.xlim(0, numpy.max(total_dos)+0.04)
matplotlib.pyplot.legend()
matplotlib.pyplot.xlabel("Phonon DOS (states/meV)")
matplotlib.pyplot.title("Atom-projected phonon DOS")
############################################ plot a2f
matplotlib.pyplot.subplot(gs[2])
matplotlib.pyplot.subplot(1,3,3)
# total a2f figure
y_max =  numpy.max(total_a2f)+choose_limit
#matplotlib.pyplot.plot(energy_range, total_a2f,color="black",linewidth=2,label=r"$\alpha^2F(\omega)$")
matplotlib.pyplot.plot(total_a2f, energy_range,color="black",linewidth=2,label=r"$\alpha^2F(\omega)$")
matplotlib.pyplot.xlabel(r"$\alpha^2F(\omega)$")
matplotlib.pyplot.xlim(0, y_max)
matplotlib.pyplot.ylim(0, dos_energy_range[-1]+choose_y_limit)
matplotlib.pyplot.legend(loc="lower right")

matplotlib.pyplot.twiny()
matplotlib.pyplot.plot(a2f_vaule, energy_range,color="red",linewidth=2,label=r"$\lambda(\omega)$")
matplotlib.pyplot.xlabel(r"$\lambda(\omega)$", color="red")
matplotlib.pyplot.tick_params(axis="x", labelcolor="red")
matplotlib.pyplot.xlim(0, y_max)
matplotlib.pyplot.legend(loc="lower right",bbox_to_anchor=(1, 0.06))


matplotlib.pyplot.tight_layout()
matplotlib.pyplot.savefig(f"{file_save_name}_phonon_EPC_analysis.png",dpi=300,bbox_inches="tight")