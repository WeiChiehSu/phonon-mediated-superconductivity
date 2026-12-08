# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 16:28:43 2026

@author: user
"""

import numpy
import matplotlib.pyplot

mu = 0.2
natom = 6
Ry_to_eV = 13.605691930242388
save_data_name = "6NB111"

file = open("lambda","r")
data = file.readlines()
file.close()
Broadening = []
lambda_data = []
dos_Ef = []
omega_ln = []
n = 3
while n < len(data):
    all_data = data[n].strip().split()
    Broadening_data = float(all_data[1]);Broadening.append(Broadening_data)
    lambda_data_n = float(all_data[3]);lambda_data.append(lambda_data_n)
    dos_Ef_data = float(all_data[5]);dos_Ef.append(dos_Ef_data)
    omega_ln_data = float(all_data[8]);omega_ln.append(omega_ln_data)
    n = n + 1
Broadening_numpy = numpy.array(Broadening)
lambda_data_numpy = numpy.array(lambda_data)
dos_Ef_data_numpy = numpy.array(dos_Ef)/(Ry_to_eV*natom)
omega_ln_numpy = numpy.array(omega_ln)
# get Tc
e = -(1.04*(1+lambda_data_numpy))/(lambda_data_numpy-mu*(1+0.62*lambda_data_numpy))
tc = (omega_ln_numpy/1.2)*(numpy.exp(e))
#plot lambda
matplotlib.pyplot.figure(figsize=(8,6))
matplotlib.pyplot.plot(Broadening_numpy,lambda_data_numpy,color="black",linewidth=1)
matplotlib.pyplot.scatter(Broadening_numpy,lambda_data_numpy,color="red",s=30)
matplotlib.pyplot.xlabel("Broadening (Ry)")
matplotlib.pyplot.ylabel(r"$\lambda$")
matplotlib.pyplot.title("Electron-phonon coupling strength")
matplotlib.pyplot.savefig("lambda.png", dpi=300)
#plot omega_ln
matplotlib.pyplot.figure(figsize=(8,6))
matplotlib.pyplot.plot(Broadening_numpy,omega_ln_numpy,color="black",linewidth=1)
matplotlib.pyplot.scatter(Broadening_numpy,omega_ln_numpy,color="red",s=30)
matplotlib.pyplot.xlabel("Broadening (Ry)")
matplotlib.pyplot.ylabel(r"$\omega_{\log}$ (K)")
matplotlib.pyplot.title("Logarithmic average phonon frequency")
matplotlib.pyplot.savefig("omega_ln.png", dpi=300)
#plot tc
matplotlib.pyplot.figure(figsize=(8,6))
matplotlib.pyplot.plot(Broadening_numpy,tc,color="black",linewidth=1)
matplotlib.pyplot.scatter(Broadening_numpy,tc,color="red",s=30)
matplotlib.pyplot.xlabel("Broadening (Ry)")
matplotlib.pyplot.ylabel(r"$T_c$ (K)")
matplotlib.pyplot.title(r"Superconducting $T_c$ ($\mu^*=0.2$)")
matplotlib.pyplot.savefig("Tc.png", dpi=300)
#plot dos_Ef
matplotlib.pyplot.figure(figsize=(8,6))
matplotlib.pyplot.plot(Broadening_numpy,dos_Ef_data_numpy,color="black",linewidth=1)
matplotlib.pyplot.scatter(Broadening_numpy,dos_Ef_data_numpy,color="red",s=30)
matplotlib.pyplot.xlabel("Broadening (Ry)")
matplotlib.pyplot.ylabel(r"$N(E_F)$")
matplotlib.pyplot.title("Density of states at Fermi energy")
matplotlib.pyplot.savefig("dos_Ef.png", dpi=300)

#save data
numpy.savez(f"{save_data_name}_tc_data.npz",Broadening=Broadening_numpy,Lambda=lambda_data_numpy,dos_Ef=dos_Ef_data_numpy,omega_ln=omega_ln_numpy)
