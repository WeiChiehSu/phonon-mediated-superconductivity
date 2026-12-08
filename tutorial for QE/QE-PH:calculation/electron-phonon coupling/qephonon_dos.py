# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 11:39:53 2026

@author: user
"""

import numpy
import matplotlib.pyplot

material = "V"
TiTle = "V"
atom_number = 1
Ry_to_meV = 13.605691930242388 * 1000;
meV_to_1_over_cm = 109737.3157 / Ry_to_meV;
save_data_name = "V61872"

# get energy_range and total_dos
band_numbers = atom_number*3
data = numpy.loadtxt(f"{material}.dos",skiprows=1)
energy_range = data[:,0]/meV_to_1_over_cm; #(mev)
total_dos = data[:,1]*meV_to_1_over_cm/atom_number
# get pdos
pdos_n = []
n = 0
while n < atom_number:
    pdos_wait = data[:,2+n]*meV_to_1_over_cm/atom_number
    pdos_n.append(pdos_wait)
    n = n + 1
pdos = numpy.array(pdos_n)
# figure
matplotlib.pyplot.figure(figsize=(8,6))
# plot total
matplotlib.pyplot.plot(energy_range,total_dos,label="total dos",color="black",linewidth=2)
# plot pdos
label_index = numpy.arange(1,atom_number+1,1)
color_index = numpy.linspace(0, 1, atom_number)
color_map = matplotlib.pyplot.get_cmap("rainbow")
color_index_numbers = color_map(color_index)
for i in range(atom_number):
    matplotlib.pyplot.plot(energy_range,pdos[i],label=f"atom {label_index[i]}",color=color_index_numbers[i],linewidth=1.5)
#plot range
matplotlib.pyplot.xlim(0, energy_range[-1]+1)
matplotlib.pyplot.ylim(0, numpy.max(total_dos)+0.04)
matplotlib.pyplot.legend()
matplotlib.pyplot.xlabel("Phonon Frequency (meV)")
matplotlib.pyplot.ylabel("Phonon DOS (states/meV)")
matplotlib.pyplot.title(f"{TiTle} Atom-projected phonon DOS")
matplotlib.pyplot.savefig(f"{TiTle}_atom_projected_phonon_DOS.png", dpi=300)

#save data
numpy.savez(f"{save_data_name}_phonon_dos_data.npz",dos_range=energy_range,total_dos=total_dos,pdos=pdos)