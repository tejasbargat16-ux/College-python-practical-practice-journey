# Experiment 02: ECE Circuit Metrics using Functions and Lambda
import math

def power(v, i):  # Function to calculate power
    return v * i

def resonant_frequency(L, C):  # Function to calculate resonant frequency
    return 1 / (2 * math.pi * math.sqrt(L * C))

def cutoff_frequency(R, C):  # Function to calculate cutoff frequency
    return 1 / (2 * math.pi * R * C)

voltage = lambda i, r: i * r  # Lambda function to calculate voltage

print("ECE CIRCUIT METRICS")  # Main program

# Power calculation
v = 12
i = 2
print("Power =", power(v, i), "Watts")

# Resonant frequency
L = 0.01
C = 0.0001
print("Resonant Frequency =", round(resonant_frequency(L, C), 2), "Hz")

# Cutoff frequency
R = 1000
C = 0.00001
print("Cutoff Frequency =", round(cutoff_frequency(R, C), 2), "Hz")

# Voltage calculation using lambda
print("Voltage =", voltage(2, 10), "Volts")