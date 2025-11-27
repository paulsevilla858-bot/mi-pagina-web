import numpy as np
import matplotlib.pyplot as plt

#Ejercico 1 Literal a (Movimiento Armónico Amortiguado)
coefRig = 2.5
amplitude_1 = 0.035
amplitude_2 = 0.06
energy_1 = (1/2)*(coefRig)*(np.pow(amplitude_1, 2))
energy_2 = (1/2)*(coefRig)*(np.pow(amplitude_2, 2))
energyTotal = energy_2-energy_1
print('La energía total perdida por el sistema es: {:.2e} s'.format(energyTotal))

#Ejercico 1 Literal c (Movimiento Armónico Amortiguado)
amplitude_1 = 0.035
amplitude_2 = 0.6
angFreqnormal = np.sqrt(coefRig/1.35)
freq = angFreqnormal*(2*np.pi)
period = 1/freq
coefAmor = 0.013
mass = 1.35
phi = 0
coefRig = 2.5
factAmor = (coefAmor)/(2*mass)
angFreq = np.sqrt((coefRig/mass)-np.pow(factAmor, 2))
time = np.linspace(0, 50 , 1000)

desp = amplitude_2*np.exp(-coefAmor*time)*np.cos(angFreq*time+phi)

plt.plot(time, desp)
plt.xlabel('Tiempo')
plt.ylabel('x(t)')
plt.title('Gráfica Movimiento Armónico Amortiguado')
plt.show()

#Ejercicio 2 Literal a (Onda en una cuerda)
amplitude_c = 0.03
print ('La amplitud de la onda es:', amplitude_c,'m')
numOnda = 4
print ('El número de onda (k) es:', numOnda)
angFreq_c = 120
print ('La frecuencia angular de la onda es:', angFreq_c, 'rad/s')
freq_c = (angFreq_c)/(2*np.pi)
print ('La frecuencia de la onda es:', freq_c, 'Hz')
period_c = 1/freq_c
print ('El periodo de la onda es:', period_c, 's')

#Ejercicio 2 literal b
veloPropagOnda = angFreq_c/numOnda
print('La velocidad de propagación de la onda es: ', veloPropagOnda, 'm/s')

#Ejercicio 2 literal c y d
x = 0.5
time_b = 0.1
veloTransversalOnda = (-angFreq_c)*amplitude_c*(np.cos((numOnda*x)-(angFreq_c*time_b)))
print('La velocidad es: ', veloTransversalOnda)

#Ejercicio 3 literal b y c
k = 10              # N/m
A = 0.2             # m
m = k / (5**2)  
x = A/3             # Posición deseada
U = 0.5 * k * x**2  # Energías
E = 0.5 * k * A**2
K = E - U
print("U/E * 100 =", 100*U/E, "%")
print("K/E * 100 =", 100*K/E, "%")