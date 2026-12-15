# Experiment 03: Parsing Simulated Sensor Streams

# Simulated sensor data
data = " Temperature:  30.5, Humidity:  65, Pressure: 1012, Temperature: 32.0 "

# 1. String manipulation
data = data.strip()
data = data.replace("  ", "")

print("Cleaned Sensor Data:")
print(data)

# 2. Split string into list
sensor_list = data.split(",")

print("\nSensor List:")
print(sensor_list)

# 3. Extract sensor values
values = []

for item in sensor_list:
    key, value = item.split(":")
    values.append((key.strip(), float(value.strip())))

# 4. Store data in tuple
sensor_tuple = tuple(values)

print("\nSensor Readings:")
print(sensor_tuple)

# 5. Display each sensor value
print("\nParsed Sensor Data:")
for name, value in sensor_tuple:
    print(name, "=", value)

# 6. Calculate average sensor reading
numbers = [value for name, value in sensor_tuple]
average = sum(numbers) / len(numbers)

print("\nAverage Reading =", round(average, 2))
