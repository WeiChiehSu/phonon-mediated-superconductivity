# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 12:36:57 2026

@author: user
"""

import numpy
import matplotlib.pyplot
import os

material = "6Nb"
TiTle = "6Nb(111)"
atom_number = 6
Broadening = 0.0120
ndos = 200
Broadening_different = 0.0020
Ry_to_meV = 13.605691930242388 * 1000;
meV_to_1_over_cm = 109737.3157 / Ry_to_meV;
save_data_name = "6NB111"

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
# get pa2f
band_numbers = atom_number*3
pa2f = []
n = 0
while n < band_numbers:
    pa2f_wait = data[:,2+n]
    pa2f.append(pa2f_wait)
    n = n + 1
# get total p2f value
pa2f_value = []
for i in range(band_numbers):
    pa2f_o = 0
    pa2f_value_wait = []
    pa2f_band = pa2f[i]
    n_a = 0
    while n_a < ndos:
        pa2f_o = pa2f_o + 2*pa2f_band[n_a]/energy_range[n_a]*d_energy
        pa2f_value_wait.append(pa2f_o)
        n_a = n_a + 1
    pa2f_value.append(pa2f_value_wait)
# total a2f figure
y_max =  numpy.max(total_a2f)+0.02
matplotlib.pyplot.figure(figsize=(8,6))
matplotlib.pyplot.plot(energy_range, total_a2f,color="black",linewidth=2,label=r"$\alpha^2F(\omega)$")
matplotlib.pyplot.xlabel("Phonon energy (meV)")
matplotlib.pyplot.ylabel(r"$\alpha^2F(\omega)$")
matplotlib.pyplot.ylim(0, y_max)
matplotlib.pyplot.legend(loc="upper left")

matplotlib.pyplot.twinx()
matplotlib.pyplot.plot(energy_range, a2f_vaule,color="red",linewidth=2,label=r"$\lambda(\omega)$")
matplotlib.pyplot.ylabel(r"$\lambda(\omega)$", color="red")
matplotlib.pyplot.tick_params(axis="y", labelcolor="red")
matplotlib.pyplot.ylim(0, y_max)
matplotlib.pyplot.legend(loc="upper right")

matplotlib.pyplot.xlim(0, energy_range[-1]+0.1)
matplotlib.pyplot.ylim(0, y_max)
matplotlib.pyplot.legend()
matplotlib.pyplot.xlabel("Phonon energy (meV)")
matplotlib.pyplot.title(f"{TiTle} Eliashberg spectral function")
matplotlib.pyplot.tight_layout()
matplotlib.pyplot.savefig(f"{TiTle}_total_a2F.png", dpi=300)

# total a2f and pa2f figure
matplotlib.pyplot.figure(figsize=(8,6))
color_index = numpy.linspace(0, 1, band_numbers)
color_map = matplotlib.pyplot.get_cmap("rainbow")
color_index_numbers = color_map(color_index)
label_index = numpy.arange(1,band_numbers+1,1)
matplotlib.pyplot.plot(energy_range, total_a2f,color="black",linewidth=2,label=r"$\alpha^2F(\omega)$")
for i in range(band_numbers):
    matplotlib.pyplot.plot(energy_range,pa2f[i],label=f"mode {label_index[i]}",color=color_index_numbers[i],linewidth=1.5)
matplotlib.pyplot.xlim(0, energy_range[-1]+0.1)
matplotlib.pyplot.ylim(0, y_max)
matplotlib.pyplot.legend()
matplotlib.pyplot.xlabel("Phonon energy (meV)")
matplotlib.pyplot.ylabel(r"$\alpha^2F(\omega)$")
matplotlib.pyplot.title(f"{TiTle} Mode-resolved Eliashberg spectral function")
matplotlib.pyplot.tight_layout()
matplotlib.pyplot.savefig(f"{TiTle}_mode_resolved_a2F.png", dpi=300)

# total all pa2f figure
os.makedirs("project_a2F", exist_ok=True)
matplotlib.pyplot.ioff()
for i in range(band_numbers):
    matplotlib.pyplot.figure(figsize=(8,6))
    matplotlib.pyplot.plot(energy_range, pa2f[i],color="black",linewidth=2,label=f"mode {label_index[i]}"r"$\alpha^2F(\omega)$")
    matplotlib.pyplot.ylabel(r"$\alpha^2F(\omega)$")
    matplotlib.pyplot.ylim(0, numpy.max(pa2f[i])+0.02)
    matplotlib.pyplot.legend(loc="upper left")
    
    matplotlib.pyplot.twinx()
    matplotlib.pyplot.plot(energy_range, pa2f_value[i],color="red",linewidth=2,label=f"mode {label_index[i]}"r"$\lambda(\omega)$")
    matplotlib.pyplot.ylabel(r"$\lambda(\omega)$", color="red")
    matplotlib.pyplot.tick_params(axis="y", labelcolor="red")
    matplotlib.pyplot.ylim(0, numpy.max(pa2f[i])+0.02)
    matplotlib.pyplot.legend(loc="upper right")

    matplotlib.pyplot.xlim(0, energy_range[-1]+0.1)
    matplotlib.pyplot.ylim(0, numpy.max(pa2f[i])+0.02)
    matplotlib.pyplot.title(f"{TiTle} Mode {label_index[i]}-resolved Eliashberg spectral function")
    matplotlib.pyplot.legend()
    matplotlib.pyplot.tight_layout()
    matplotlib.pyplot.savefig(f"project_a2F/{TiTle}_mode {label_index[i]}_a2F.png", dpi=300)
    matplotlib.pyplot.close()

# check difference with 
pa2f_array = numpy.array(pa2f)
pa2f_sum = numpy.sum(pa2f_array, axis=0)
difference = numpy.max(numpy.abs(total_a2f-pa2f_sum))
print("The difference of total pa2f and lambda : ",difference)

#save data
numpy.savez(f"{save_data_name}_a2f_data.npz",a2f_range=energy_range,total_a2f=total_a2f,a2f_vaule_sum=a2f_vaule,pa2f=pa2f,pa2f_value_sum=pa2f_value)

