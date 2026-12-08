# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 13:27:55 2026

@author: wei-chieh Su
"""

import numpy
import matplotlib.pyplot

materials = ["V61248", "V61648", "V61854",
             "V61872", "V61890", "V62448"]

colors = ["black", "blue", "green",
          "red", "orange", "purple"]
y_min = 0
y_max = 35
# plot
matplotlib.pyplot.figure(figsize=(8,6))
for i in range(len(materials)):
    data = numpy.load(f"{materials[i]}_phonon_band_data.npz")
    k_path = data["k_path"]
    band = data["band"]
    labels = data["labels"]
    hp_position = data["hp_position"]
    data.close()
    band_numbers = band.shape[1]
    # Normalize the path
    k_max = k_path[-1]
    k_path = k_path / k_max
    hp_position = hp_position / k_max
    for j in range(band_numbers):
        if j == 0:
            lab = materials[i]
        else:
            lab = None
        matplotlib.pyplot.plot(k_path, band[:,j],color=colors[i],linewidth=1.5,label=lab)
for k in range(len(hp_position)):
    matplotlib.pyplot.axvline(x=hp_position[k], color="black", linewidth=0.5)
matplotlib.pyplot.axhline(y=0, color="black", linestyle="--")
matplotlib.pyplot.xticks(hp_position, labels)
matplotlib.pyplot.xlim(0,1)
matplotlib.pyplot.ylim(y_min, y_max)
matplotlib.pyplot.ylabel("Phonon energy (meV)")
matplotlib.pyplot.legend()
matplotlib.pyplot.title("Phonon Dispersion Comparison")
matplotlib.pyplot.tight_layout()
matplotlib.pyplot.savefig("V_phonon_band_comparison.png", dpi=300)