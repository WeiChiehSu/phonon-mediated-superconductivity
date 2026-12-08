# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 13:02:20 2026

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
y_max = 1.75
# plot
matplotlib.pyplot.figure(figsize=(8,6))
for i in range(len(materials)):
    data = numpy.load(f"{materials[i]}_a2f_data.npz")
    a2f_range = data["a2f_range"]
    total_a2f = data["total_a2f"]
    a2f_vaule_sum = data["a2f_vaule_sum"]
    data.close()
    matplotlib.pyplot.plot(a2f_range, total_a2f,color=colors[i], label=materials[i])
    matplotlib.pyplot.plot(a2f_range, a2f_vaule_sum,color=colors[i])
    matplotlib.pyplot.title("Eliashberg spectral function comparison")
    matplotlib.pyplot.legend()
matplotlib.pyplot.xlabel("Phonon energy (meV)")
matplotlib.pyplot.ylabel(r"$\alpha^2F(\omega)$")
matplotlib.pyplot.ylim(y_min, y_max)

matplotlib.pyplot.twinx()
matplotlib.pyplot.ylabel(r"$\lambda(\omega)$", color="red")
matplotlib.pyplot.tick_params(axis="y", labelcolor="red")
matplotlib.pyplot.xlim(x_min, x_max)
matplotlib.pyplot.ylim(y_min, y_max)

matplotlib.pyplot.xlabel("Phonon energy (meV)")
matplotlib.pyplot.savefig("V_a2f_comparison.png", dpi=300)