import numpy as np
import matplotlib.pyplot as plt 


amplitude = 1.0
coefAmor = 0.15
mass = 1
phi = 0
coefRig = 0.9
factAmor = (coefAmor)/(2*mass)
angFreq = np.sqrt((coefRig/mass)-np.pow(factAmor, 2))
time = np.linspace(0, 50 , 1000)

desp = amplitude*np.exp(-coefAmor*time)*np.cos(angFreq*time+phi)

amplitude_b = 1.0
coefAmor_b = 0.15
mass_b = 4
phi = 0
coefRig_b = 0.9
factAmor_b = (coefAmor_b)/(2*mass_b)
angFreq_b = np.sqrt((coefRig_b/mass_b)-np.pow(factAmor_b, 2))
time_b = np.linspace(0, 50 , 1000)

desp_b = amplitude_b*np.exp(-coefAmor_b*time_b)*np.cos(angFreq_b*time_b+phi)

amplitude_c = 1.0
phi = 0
factAmor_c = 1.5
angFreq_c = 1.5
time_c = np.linspace(0, 50 , 1000)

desp_c = amplitude_b*np.exp(-factAmor_c*time_c)*np.cos(angFreq_c*time_b+phi)
plt.figure(figsize=(10, 5))
plt.plot(time,desp, label='x(t)', color='blue')
plt.plot(time_b,desp_b, color='red')
plt.plot(time_c,desp_c, color='green')
plt.title('MAS Amortiguado')
plt.xlabel('Tiempo (s)')
plt.ylabel('Posición (m)')
plt.grid(True)
plt.show() 