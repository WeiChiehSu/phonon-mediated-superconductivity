# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 12:33:28 2026

@author: wei-chieh Su
"""

import numpy
import matplotlib.pyplot

materials = ["V61248", "V61648", "V61854",
             "V61872", "V61890", "V62448"]

colors = ["black", "blue", "green",
          "red", "orange", "purple"]
mu = 0.368
# plot tc dos lambda wlog
matplotlib.pyplot.figure(figsize=(8,6))
for i in range(len(materials)):
    data = numpy.load(f"{materials[i]}_tc_data.npz")
    Broadening = data["Broadening"]
    Lambda = data["Lambda"]
    dos_Ef = data["dos_Ef"]
    omega_ln = data["omega_ln"]
    data.close()
    e = -(1.04*(1+Lambda))/(Lambda-mu*(1+0.62*Lambda))
    tc = (omega_ln/1.2)*(numpy.exp(e))
    matplotlib.pyplot.plot(Broadening, tc,color=colors[i], label=materials[i])
    matplotlib.pyplot.scatter(Broadening, tc,color=colors[i],s=10)
    matplotlib.pyplot.xlabel("Broadening (Ry)")
    matplotlib.pyplot.ylabel(r"$T_c$ (K)")
    matplotlib.pyplot.title(r"$T_c$ compare k mesh and q mesh")
    matplotlib.pyplot.legend()
matplotlib.pyplot.savefig("V_Tc_comparison.png", dpi=300)
# plot lambda
matplotlib.pyplot.figure(figsize=(8,6))
for i in range(len(materials)):
    data = numpy.load(f"{materials[i]}_tc_data.npz")
    Broadening = data["Broadening"]
    data.close()
    matplotlib.pyplot.plot(Broadening, Lambda,color=colors[i], label=materials[i])
    matplotlib.pyplot.scatter(Broadening, Lambda,color=colors[i],s=10)
    matplotlib.pyplot.xlabel("Broadening (Ry)")
    matplotlib.pyplot.ylabel(r"$\lambda$")
    matplotlib.pyplot.title(r"$\lambda$ compare k mesh and q mesh")
    matplotlib.pyplot.legend()
matplotlib.pyplot.savefig("V_lambda_comparison.png", dpi=300)
# plot dos
matplotlib.pyplot.figure(figsize=(8,6))
for i in range(len(materials)):
    data = numpy.load(f"{materials[i]}_tc_data.npz")
    Broadening = data["Broadening"]
    dos_Ef = data["dos_Ef"]
    data.close()
    matplotlib.pyplot.plot(Broadening, dos_Ef,color=colors[i], label=materials[i])
    matplotlib.pyplot.scatter(Broadening, dos_Ef,color=colors[i],s=10)
    matplotlib.pyplot.xlabel("Broadening (Ry)")
    matplotlib.pyplot.ylabel(r"$N(E_F)$")
    matplotlib.pyplot.title(r"$N(E_F)$ compare k mesh and q mesh")
    matplotlib.pyplot.legend()
matplotlib.pyplot.savefig("V_dos_comparison.png", dpi=300)
# plot omega_ln
matplotlib.pyplot.figure(figsize=(8,6))
for i in range(len(materials)):
    data = numpy.load(f"{materials[i]}_tc_data.npz")
    Broadening = data["Broadening"]
    omega_ln = data["omega_ln"]
    data.close()
    matplotlib.pyplot.plot(Broadening, omega_ln,color=colors[i], label=materials[i])
    matplotlib.pyplot.scatter(Broadening, omega_ln,color=colors[i],s=10)
    matplotlib.pyplot.xlabel("Broadening (Ry)")
    matplotlib.pyplot.ylabel(r"$\omega_{\log}$ (K)")
    matplotlib.pyplot.title(r"$\omega_{\log}$ (K) compare k mesh and q mesh")
    matplotlib.pyplot.legend()
matplotlib.pyplot.savefig("V_omega_ln_comparison.png", dpi=300)