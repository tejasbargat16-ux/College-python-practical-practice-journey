# Experiment 01: Signal Threshold Classification using Control Flow
threshold: float = 5.0

# 1. if-else: Check one signal value
single_signal: float = 7.2
print("--- 1. Single Signal (if-else) ---")
if single_signal >= threshold:
    print(f"Signal {single_signal} -> HIGH")
else:
    print(f"Signal {single_signal} -> LOW")

# 2. for loop: Classify a list of signal readings
signal_list: list[float] = [2.1, 5.0, 8.4, 3.9, 6.5]
print("\n--- 2. Signal List (for loop) ---")
for value in signal_list:
    if value >= threshold:
        print(f"{value} -> HIGH")
    else:
        print(f"{value} -> LOW")

# 3. while loop: Keep checking until threshold is reached
stream_readings: list[float] = [1.5, 2.8, 4.2, 6.1, 7.5]
index: int = 0
print("\n--- 3. Monitoring Stream (while loop) ---")
while index < len(stream_readings):
    current: float = stream_readings[index]
    if current >= threshold:
        print(f"Reading {current} -> HIGH (threshold reached)")
        break
    print(f"Reading {current} -> LOW")
    index += 1
