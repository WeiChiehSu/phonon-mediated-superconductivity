# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 13:19:25 2026

@author: wei-chieh Su
"""

import numpy
import matplotlib.pyplot

materials = ["V61248", "V61648", "V61854",
             "V61872", "V61890", "V62448"]

colors = ["black", "blue", "green",
          "red", "orange", "purple"]
x_min = 0
x_max = 33.5
y_min = 0
y_max = 0.4
# plot
matplotlib.pyplot.figure(figsize=(8,6))
for i in range(len(materials)):
    data = numpy.load(f"{materials[i]}_phonon_dos_data.npz")
    dos_range = data["dos_range"]
    total_dos = data["total_dos"]
    data.close()
    matplotlib.pyplot.plot(dos_range, total_dos,color=colors[i], label=materials[i])
    matplotlib.pyplot.legend()
matplotlib.pyplot.xlabel("Phonon energy (meV)")
matplotlib.pyplot.ylabel("Phonon DOS (states/meV)")
matplotlib.pyplot.title(r"total phonon DOS comparison")
matplotlib.pyplot.xlim(x_min, x_max)
matplotlib.pyplot.ylim(y_min, y_max)
matplotlib.pyplot.savefig("V_phonon_dos_comparison.png", dpi=300)
matplotlib.pyplot.savefig("V_phonon_dos_comparison.png", dpi=300)