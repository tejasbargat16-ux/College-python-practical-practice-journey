# Python for Data Handling & Automation Lab

A collection of 11 Python experiments for Electronics & Communication Engineering (ECE) lab work — covering control flow, functions and lambdas, strings/lists/tuples, dictionaries and sets, file I/O, CSV processing, exception handling, file-system automation, log analysis, and data visualization with Pandas & Matplotlib.

Each experiment contains a self-contained Python script in the [`experiments/`](experiments/) folder, listed below with its aim, concepts, code, how to run it, and expected output.

## Table of Contents

- [Experiment 01 — Signal Threshold Classification using Control Flow](#experiment-01-signal-threshold-classification-using-control-flow) (`CO1`)
- [Experiment 02 — ECE Circuit Metrics using Functions and Lambda](#experiment-02-ece-circuit-metrics-using-functions-and-lambda) (`CO1`)
- [Experiment 03 — Parsing Simulated Sensor Streams](#experiment-03-parsing-simulated-sensor-streams) (`CO1`)
- [Experiment 04 — Dictionaries and Sets for Component Inventory](#experiment-04-dictionaries-and-sets-for-component-inventory) (`CO2`)
- [Experiment 05 — Text File I/O & Numerical Data Cleaning](#experiment-05-text-file-io--numerical-data-cleaning) (`CO2`)
- [Experiment 06 — Automated CSV Telemetry Processing](#experiment-06-automated-csv-telemetry-processing) (`CO3`)
- [Experiment 07 — Robust Exception Handling (try-except-else-finally)](#experiment-07-robust-exception-handling-try-except-else-finally) (`CO3`)
- [Experiment 08 — File System Automation with os and shutil](#experiment-08-file-system-automation-with-os-and-shutil) (`CO4`)
- [Experiment 09 — Automated System Log Analyzer](#experiment-09-automated-system-log-analyzer) (`CO4`)
- [Experiment 10 — Statistical Analysis & Visualization with Pandas & Matplotlib](#experiment-10-statistical-analysis--visualization-with-pandas--matplotlib) (`CO5`)
- [Experiment 11 — End-to-End Automated Data Processing & Reporting Pipeline](#experiment-11-end-to-end-automated-data-processing--reporting-pipeline) (`CO5`)

## Repository Structure

```text
python-data-handling-and-automation-lab/
├── README.md
├── requirements.txt          # pandas + matplotlib (Experiment 10 only)
└── experiments/
    ├── exp01_signal_threshold.py   # Exp 01: Signal Threshold Classification using Control Flow
    ├── exp02_ece_circuit_metrics.py   # Exp 02: ECE Circuit Metrics using Functions and Lambda
    ├── exp03_sensor_stream_parsing.py   # Exp 03: Parsing Simulated Sensor Streams
    ├── exp04_inventory_dict_sets.py   # Exp 04: Dictionaries and Sets for Component Inventory
    ├── exp05_text_file_cleaning.py   # Exp 05: Text File I/O & Numerical Data Cleaning
    ├── exp06_csv_telemetry.py   # Exp 06: Automated CSV Telemetry Processing
    ├── exp07_exception_handling.py   # Exp 07: Robust Exception Handling (try-except-else-finally)
    ├── exp08_file_automation.py   # Exp 08: File System Automation with os and shutil
    ├── exp09_log_analyzer.py   # Exp 09: Automated System Log Analyzer
    ├── exp10_pandas_analysis.py   # Exp 10: Statistical Analysis & Visualization with Pandas & Matplotlib
    └── exp11_data_pipeline.py   # Exp 11: End-to-End Automated Data Processing & Reporting Pipeline
```

## Requirements

- Python 3.x
- VS Code or Jupyter Notebook (recommended)
- For Experiment 10 only: `pandas` and `matplotlib` (install with `pip install -r requirements.txt`)

All other experiments use only the Python standard library (`math`, `csv`, `os`, `shutil`).

## How to Run

Clone or download this repository, open a terminal in the repository folder, and run any experiment with:

```bash
python experiments/exp01_signal_threshold.py
```

Replace the filename with the experiment you want to run (see the index below). Some experiments create output files or folders (for example `telemetry.csv`, `clean_data.txt`, `report.txt`, or the `Files/`/`Images/`/`Documents/` folders) in the folder you run them from.

## Experiments Index

| No. | Experiment | File | CO | Key Concepts |
|-----|------------|------|----|--------------|
| 01 | [Signal Threshold Classification using Control Flow](#experiment-01-signal-threshold-classification-using-control-flow) | [`experiments/exp01_signal_threshold.py`](experiments/exp01_signal_threshold.py) | CO1 | `if-else` branching, `for` loops, `while` loops, `break`, lists, type hints |
| 02 | [ECE Circuit Metrics using Functions and Lambda](#experiment-02-ece-circuit-metrics-using-functions-and-lambda) | [`experiments/exp02_ece_circuit_metrics.py`](experiments/exp02_ece_circuit_metrics.py) | CO1 | User-defined functions (`def`), lambda expressions, `math` module (`math.pi`, `math.sqrt()`), rounding with `round()` |
| 03 | [Parsing Simulated Sensor Streams](#experiment-03-parsing-simulated-sensor-streams) | [`experiments/exp03_sensor_stream_parsing.py`](experiments/exp03_sensor_stream_parsing.py) | CO1 | String methods (`strip()`, `replace()`, `split()`), lists, tuples, type conversion with `float()`, list comprehensions |
| 04 | [Dictionaries and Sets for Component Inventory](#experiment-04-dictionaries-and-sets-for-component-inventory) | [`experiments/exp04_inventory_dict_sets.py`](experiments/exp04_inventory_dict_sets.py) | CO2 | Dictionaries (`.items()`, `.get()`), sets (`set()`, `.add()`, `.discard()`), duplicate removal |
| 05 | [Text File I/O & Numerical Data Cleaning](#experiment-05-text-file-io--numerical-data-cleaning) | [`experiments/exp05_text_file_cleaning.py`](experiments/exp05_text_file_cleaning.py) | CO2 | File I/O with context managers (`with open(...)`), `readlines()`, `strip()`, `isdigit()`, writing cleaned data |
| 06 | [Automated CSV Telemetry Processing](#experiment-06-automated-csv-telemetry-processing) | [`experiments/exp06_csv_telemetry.py`](experiments/exp06_csv_telemetry.py) | CO3 | `csv` module, `csv.writer`, `csv.DictReader`, column-wise extraction, averages |
| 07 | [Robust Exception Handling (try-except-else-finally)](#experiment-07-robust-exception-handling-try-except-else-finally) | [`experiments/exp07_exception_handling.py`](experiments/exp07_exception_handling.py) | CO3 | `try` / `except` / `finally`, `FileNotFoundError`, `ValueError`, `TypeError`, `ZeroDivisionError` |
| 08 | [File System Automation with os and shutil](#experiment-08-file-system-automation-with-os-and-shutil) | [`experiments/exp08_file_automation.py`](experiments/exp08_file_automation.py) | CO4 | `os.makedirs()`, `os.listdir()`, `os.path.join()`, `shutil.move()`, `os.rename()`, extension-based sorting |
| 09 | [Automated System Log Analyzer](#experiment-09-automated-system-log-analyzer) | [`experiments/exp09_log_analyzer.py`](experiments/exp09_log_analyzer.py) | CO4 | File reading, filtering with conditionals, counting occurrences with a dictionary, report export |
| 10 | [Statistical Analysis & Visualization with Pandas & Matplotlib](#experiment-10-statistical-analysis--visualization-with-pandas--matplotlib) | [`experiments/exp10_pandas_analysis.py`](experiments/exp10_pandas_analysis.py) | CO5 | Pandas DataFrame, descriptive statistics (`mean()`, `max()`, `min()`), Matplotlib bar chart |
| 11 | [End-to-End Automated Data Processing & Reporting Pipeline](#experiment-11-end-to-end-automated-data-processing--reporting-pipeline) | [`experiments/exp11_data_pipeline.py`](experiments/exp11_data_pipeline.py) | CO5 | CSV ingestion, validation with `try`/`except`, range filtering, KPI calculation (average, max, min), report export |

## Experiment 01 — Signal Threshold Classification using Control Flow

**Aim (CO1):** To write Python programs demonstrating control flow structures (if-else, for, while) for signal threshold classification.

**Key concepts:** `if-else` branching, `for` loops, `while` loops, `break`, lists, type hints

**File:** [`experiments/exp01_signal_threshold.py`](experiments/exp01_signal_threshold.py)

**Run:**

```bash
python experiments/exp01_signal_threshold.py
```

<details>
<summary>View code</summary>

```python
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
```

</details>

**Expected output:**

```text
--- 1. Single Signal (if-else) ---
Signal 7.2 -> HIGH

--- 2. Signal List (for loop) ---
2.1 -> LOW
5.0 -> HIGH
8.4 -> HIGH
3.9 -> LOW
6.5 -> HIGH

--- 3. Monitoring Stream (while loop) ---
Reading 1.5 -> LOW
Reading 2.8 -> LOW
Reading 4.2 -> LOW
Reading 6.1 -> HIGH (threshold reached)
```

**Result / Conclusion:** Control flow structures (`if-else`, `for`, and `while`) were successfully implemented to classify discrete signal samples and detect threshold crossings.

---

## Experiment 02 — ECE Circuit Metrics using Functions and Lambda

**Aim (CO1):** To develop modular Python scripts using functions and lambda expressions to calculate ECE circuit metrics (power dissipation, resonant frequency, cutoff frequency).

**Key concepts:** User-defined functions (`def`), lambda expressions, `math` module (`math.pi`, `math.sqrt()`), rounding with `round()`

**File:** [`experiments/exp02_ece_circuit_metrics.py`](experiments/exp02_ece_circuit_metrics.py)

**Run:**

```bash
python experiments/exp02_ece_circuit_metrics.py
```

<details>
<summary>View code</summary>

```python
# Experiment 02: ECE Circuit Metrics using Functions and Lambda
import math
# Function to calculate power
def power(v, i):
    return v * i
# Function to calculate resonant frequency
def resonant_frequency(L, C):
    return 1 / (2 * math.pi * math.sqrt(L * C))
# Function to calculate cutoff frequency
def cutoff_frequency(R, C):
    return 1 / (2 * math.pi * R * C)
# Lambda function to calculate voltage
voltage = lambda i, r: i * r
# Main program
print("ECE CIRCUIT METRICS")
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
```

</details>

**Expected output:**

```text
ECE CIRCUIT METRICS
Power = 24 Watts
Resonant Frequency = 159.15 Hz
Cutoff Frequency = 15.92 Hz
Voltage = 20 Volts
```

**Result / Conclusion:** Modular user-defined functions and lambda expressions were developed and validated for computing fundamental ECE circuit parameters: power `P = V × I`, resonant frequency `fr = 1 / (2π√(LC))`, cutoff frequency `fc = 1 / (2πRC)`, and voltage `V = I × R`.

---

## Experiment 03 — Parsing Simulated Sensor Streams

**Aim (CO1):** To implement data manipulation techniques on Python Strings, Lists, and Tuples to clean and parse simulated sensor streams.

**Key concepts:** String methods (`strip()`, `replace()`, `split()`), lists, tuples, type conversion with `float()`, list comprehensions

**File:** [`experiments/exp03_sensor_stream_parsing.py`](experiments/exp03_sensor_stream_parsing.py)

**Run:**

```bash
python experiments/exp03_sensor_stream_parsing.py
```

<details>
<summary>View code</summary>

```python
# Experiment 03: Parsing Simulated Sensor Streams
# Simulated sensor data
data = " Temperature:  30.5, Humidity:  65, Pressure: 1012, Temperature: 32.0 "
# 1. String manipulation
data = data.strip()
data = data.replace(" ", "")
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
```

</details>

**Expected output:**

```text
Cleaned Sensor Data:
Temperature:30.5,Humidity:65,Pressure:1012,Temperature:32.0

Sensor List:
['Temperature:30.5', 'Humidity:65', 'Pressure:1012', 'Temperature:32.0']

Sensor Readings:
(('Temperature', 30.5), ('Humidity', 65.0), ('Pressure', 1012.0), ('Temperature', 32.0))

Parsed Sensor Data:
Temperature = 30.5
Humidity = 65.0
Pressure = 1012.0
Temperature = 32.0

Average Reading = 284.88
```

**Result / Conclusion:** String manipulation methods along with Lists and Tuples were effectively applied to sanitize and structure simulated UART sensor streams.

---

## Experiment 04 — Dictionaries and Sets for Component Inventory

**Aim (CO2):** To perform key-value operations using Python Dictionaries and Sets to organize component inventories and remove duplicate data records.

**Key concepts:** Dictionaries (`.items()`, `.get()`), sets (`set()`, `.add()`, `.discard()`), duplicate removal

**File:** [`experiments/exp04_inventory_dict_sets.py`](experiments/exp04_inventory_dict_sets.py)

**Run:**

```bash
python experiments/exp04_inventory_dict_sets.py
```

<details>
<summary>View code</summary>

```python
# Experiment 04: Dictionaries and Sets for Component Inventory
# Dictionary to store component inventory
inventory = {
    "Resistor": 10,
    "Capacitor": 20,
    "Transistor": 15,
    "Diode": 25
}
# Display inventory
print("Component Inventory:")
for key, value in inventory.items():
    print(key, ":", value)
# Add a new component
inventory["LED"] = 30
# Update component quantity
inventory["Resistor"] = 50
print("\nUpdated Inventory:")
print(inventory)
# Search for a component
print("\nResistor Quantity:", inventory.get("Resistor"))
# Set to remove duplicate records
components = ["Resistor", "Capacitor", "Diode",
              "Resistor", "LED", "Diode", "LED"]
unique_components = set(components)
print("\nOriginal Component List:")
print(components)
print("\nComponents Without Duplicates:")
print(unique_components)
# Add and remove elements from set
unique_components.add("Transistor")
unique_components.discard("Diode")
print("\nFinal Component Set:")
print(unique_components)
```

</details>

**Expected output:**

```text
Component Inventory:
Resistor : 10
Capacitor : 20
Transistor : 15
Diode : 25

Updated Inventory:
{'Resistor': 50, 'Capacitor': 20, 'Transistor': 15, 'Diode': 25, 'LED': 30}

Resistor Quantity: 50

Original Component List:
['Resistor', 'Capacitor', 'Diode', 'Resistor', 'LED', 'Diode', 'LED']

Components Without Duplicates:
{'Resistor', 'Capacitor', 'Diode', 'LED'}

Final Component Set:
{'Resistor', 'Capacitor', 'LED', 'Transistor'}
```

**Result / Conclusion:** Dictionaries and Sets enabled rapid key-value inventory management, duplicate elimination, and bill-of-materials comparison. Note: set element order may vary between runs.

---

## Experiment 05 — Text File I/O & Numerical Data Cleaning

**Aim (CO2):** To write a Python program to read, clean, and write raw numerical data stored in text (.txt) files.

**Key concepts:** File I/O with context managers (`with open(...)`), `readlines()`, `strip()`, `isdigit()`, writing cleaned data

**File:** [`experiments/exp05_text_file_cleaning.py`](experiments/exp05_text_file_cleaning.py)

**Run:**

```bash
python experiments/exp05_text_file_cleaning.py
```

<details>
<summary>View code</summary>

```python
# Experiment 05: Text File I/O & Numerical Data Cleaning
# Create a text file with raw data
with open("raw_data.txt", "w") as file:
    file.write("10\n20\nabc\n30\n\n40\n50\nxyz\n")
# Read raw data from file
with open("raw_data.txt", "r") as file:
    data = file.readlines()
# Clean the data
clean_data = []
for value in data:
    value = value.strip()
    if value.isdigit():
        clean_data.append(int(value))
# Write cleaned data into a new file
with open("clean_data.txt", "w") as file:
    for num in clean_data:
        file.write(str(num) + "\n")
# Display results
print("Raw Data:", data)
print("Cleaned Data:", clean_data)
print("Cleaned data saved successfully!")
```

</details>

**Expected output:**

```text
Raw Data: ['10\n', '20\n', 'abc\n', '30\n', '\n', '40\n', '50\n', 'xyz\n']
Cleaned Data: [10, 20, 30, 40, 50]
Cleaned data saved successfully!
```

**Result / Conclusion:** File I/O operations with context managers were successfully used to sanitize noisy text-based numerical logs. Running the script creates `raw_data.txt` and writes the cleaned values to `clean_data.txt`.

---

## Experiment 06 — Automated CSV Telemetry Processing

**Aim (CO3):** To implement automated CSV file reading, writing, and column-wise data extraction for logged telemetry data.

**Key concepts:** `csv` module, `csv.writer`, `csv.DictReader`, column-wise extraction, averages

**File:** [`experiments/exp06_csv_telemetry.py`](experiments/exp06_csv_telemetry.py)

**Run:**

```bash
python experiments/exp06_csv_telemetry.py
```

<details>
<summary>View code</summary>

```python
# Experiment 06: Automated CSV Telemetry Processing
import csv
# 1. Write telemetry data into CSV file
with open("telemetry.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Temperature", "Humidity", "Voltage"])
    writer.writerow([30, 60, 12])
    writer.writerow([32, 65, 11])
    writer.writerow([28, 55, 13])
print("CSV file created successfully!")
# 2. Read CSV file
with open("telemetry.csv", "r") as file:
    reader = csv.DictReader(file)
    temperature = []
    humidity = []
    voltage = []
    for row in reader:
        temperature.append(float(row["Temperature"]))
        humidity.append(float(row["Humidity"]))
        voltage.append(float(row["Voltage"]))
# 3. Display column-wise data
print("\nTemperature:", temperature)
print("Humidity:", humidity)
print("Voltage:", voltage)
# 4. Calculate average temperature
avg = sum(temperature) / len(temperature)
print("\nAverage Temperature:", avg)
```

</details>

**Expected output:**

```text
CSV file created successfully!

Temperature: [30.0, 32.0, 28.0]
Humidity: [60.0, 65.0, 55.0]
Voltage: [12.0, 11.0, 13.0]

Average Temperature: 30.0
```

**Result / Conclusion:** Automated CSV reading, column-wise channel extraction, and average calculation were successfully executed using `csv.DictReader`. Running the script creates `telemetry.csv`.

---

## Experiment 07 — Robust Exception Handling (try-except-else-finally)

**Aim (CO3):** To create robust Python scripts using try-except-finally blocks to handle file-not-found, type, and value errors gracefully.

**Key concepts:** `try` / `except` / `finally`, `FileNotFoundError`, `ValueError`, `TypeError`, `ZeroDivisionError`

**File:** [`experiments/exp07_exception_handling.py`](experiments/exp07_exception_handling.py)

**Run:**

```bash
python experiments/exp07_exception_handling.py
```

<details>
<summary>View code</summary>

```python
# Experiment 07: Robust Exception Handling (try-except-else-finally)
try:
    # Open a file
    file = open("data.txt", "r")
    # Read data
    data = file.read()
    print("File Data:", data)
    # Convert input into integer
    num = int(input("Enter a number: "))
    result = 100 / num
    print("Result:", result)
except FileNotFoundError:
    print("Error: File not found!")
except ValueError:
    print("Error: Please enter a valid number!")
except TypeError:
    print("Error: Invalid data type!")
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
finally:
    print("Program execution completed!")
```

</details>

**Expected output:**

```text
Error: File not found!
Program execution completed!
```

**Result / Conclusion:** Multi-branch try-except structures prevented unhandled crashes and ensured predictable execution completion. To try the other cases, create a file named `data.txt` containing `Hello Python`, run the script again, and enter `abc` (invalid input) or `5` (valid input, result `20.0`).

---

## Experiment 08 — File System Automation with os and shutil

**Aim (CO4):** To develop a script using the `os` and `shutil` modules to automate file system tasks (directory creation, file sorting, and bulk renaming).

**Key concepts:** `os.makedirs()`, `os.listdir()`, `os.path.join()`, `shutil.move()`, `os.rename()`, extension-based sorting

**File:** [`experiments/exp08_file_automation.py`](experiments/exp08_file_automation.py)

**Run:**

```bash
python experiments/exp08_file_automation.py
```

<details>
<summary>View code</summary>

```python
# Experiment 08: File System Automation with os and shutil
import os
import shutil
# 1. Create directories
os.makedirs("Files", exist_ok=True)
os.makedirs("Images", exist_ok=True)
os.makedirs("Documents", exist_ok=True)
print("Directories created successfully!")
# 2. Create sample files
files = ["photo.jpg", "notes.txt", "image.png"]
for name in files:
    with open("Files/" + name, "w") as f:
        f.write("Sample data")
# 3. Sort files into folders
for file in os.listdir("Files"):
    source = os.path.join("Files", file)
    if file.endswith((".jpg", ".png")):
        shutil.move(source, "Images")
    elif file.endswith(".txt"):
        shutil.move(source, "Documents")
print("Files sorted successfully!")
# 4. Bulk rename files
count = 1
for file in os.listdir("Images"):
    old_name = os.path.join("Images", file)
    new_name = os.path.join("Images", "Photo" + str(count) + ".jpg")
    os.rename(old_name, new_name)
    count += 1
print("Files renamed successfully!")
```

</details>

**Expected output:**

```text
Directories created successfully!
Files sorted successfully!
Files renamed successfully!
```

**Result / Conclusion:** Automated directory creation, extension-based sorting, and bulk file renaming were successfully implemented using `os` and `shutil`. Running the script creates `Files/`, `Images/`, and `Documents/` folders and sorts the sample files into them.

---

## Experiment 09 — Automated System Log Analyzer

**Aim (CO4):** To build an automated log analyzer script that parses system log files, filters error codes, and exports a summary report.

**Key concepts:** File reading, filtering with conditionals, counting occurrences with a dictionary, report export

**File:** [`experiments/exp09_log_analyzer.py`](experiments/exp09_log_analyzer.py)

**Run:**

```bash
python experiments/exp09_log_analyzer.py
```

<details>
<summary>View code</summary>

```python
# Experiment 09: Automated System Log Analyzer
# Automated Log Analyzer
# 1. Create a sample log file
with open("system.log", "w") as file:
    file.write("INFO: System started\n")
    file.write("ERROR 404: Page not found\n")
    file.write("INFO: User logged in\n")
    file.write("ERROR 500: Server error\n")
    file.write("ERROR 404: Page not found\n")
# 2. Read the log file
with open("system.log", "r") as file:
    logs = file.readlines()
# 3. Filter error messages
errors = []
for line in logs:
    if "ERROR" in line:
        errors.append(line.strip())
# 4. Count error codes
error_count = {}
for error in errors:
    code = error.split()[1].replace(":", "")
    if code in error_count:
        error_count[code] += 1
    else:
        error_count[code] = 1
# 5. Display error summary
print("Total Errors:", len(errors))
print("\nError Details:")
for code, count in error_count.items():
    print("Error", code, ":", count, "times")
# 6. Export summary report
with open("report.txt", "w") as file:
    file.write("LOG ANALYSIS REPORT\n")
    file.write("-------------------\n")
    file.write("Total Errors: " + str(len(errors)) + "\n")
    for code, count in error_count.items():
        file.write("Error " + code + ": " + str(count) + " times\n")
print("\nReport generated successfully!")
```

</details>

**Expected output:**

```text
Total Errors: 3

Error Details:
Error 404 : 2 times
Error 500 : 1 times

Report generated successfully!
```

**Result / Conclusion:** The automated log analyzer parsed system logs, filtered error entries, counted error codes, and exported an actionable summary report to `report.txt`.

---

## Experiment 10 — Statistical Analysis & Visualization with Pandas & Matplotlib

**Aim (CO5):** To implement basic data aggregation, statistical analysis, and plot generation on a tabular dataset using Python libraries.

**Key concepts:** Pandas DataFrame, descriptive statistics (`mean()`, `max()`, `min()`), Matplotlib bar chart

**File:** [`experiments/exp10_pandas_analysis.py`](experiments/exp10_pandas_analysis.py)

**Run:**

```bash
python experiments/exp10_pandas_analysis.py
```

<details>
<summary>View code</summary>

```python
# Experiment 10: Statistical Analysis & Visualization with Pandas & Matplotlib
import pandas as pd
import matplotlib.pyplot as plt
# 1. Create a tabular dataset
data = {
    "Sensor": ["S1", "S2", "S3", "S4", "S5"],
    "Temperature": [30, 32, 28, 35, 31],
    "Humidity": [60, 65, 55, 70, 62]
}
df = pd.DataFrame(data)
# 2. Display dataset
print("Original Dataset:")
print(df)
# 3. Statistical analysis
print("\nStatistical Analysis:")
print("Average Temperature:", df["Temperature"].mean())
print("Maximum Temperature:", df["Temperature"].max())
print("Minimum Temperature:", df["Temperature"].min())
# 4. Data aggregation
print("\nData Aggregation:")
print(df[["Temperature", "Humidity"]].mean())
# 5. Generate bar graph
plt.bar(df["Sensor"], df["Temperature"], color="green")
plt.xlabel("Sensor")
plt.ylabel("Temperature")
plt.title("Sensor Temperature Analysis")
plt.show()
print("\nGraph generated successfully!")
```

</details>

**Expected output:**

```text
Original Dataset:
  Sensor  Temperature  Humidity
0     S1           30        60
1     S2           32        65
2     S3           28        55
3     S4           35        70
4     S5           31        62

Statistical Analysis:
Average Temperature: 31.2
Maximum Temperature: 35
Minimum Temperature: 28

Data Aggregation:
Temperature    31.2
Humidity       62.4

Graph generated successfully!
```

**Result / Conclusion:** Tabular statistical aggregation and Matplotlib bar-chart visualization were successfully performed using Pandas and Matplotlib. Table formatting may vary slightly by library version.

---

## Experiment 11 — End-to-End Automated Data Processing & Reporting Pipeline

**Aim (CO5):** To develop an end-to-end automation tool that fetches input datasets, validates/cleans records, computes key metrics, and exports a formatted summary report.

**Key concepts:** CSV ingestion, validation with `try`/`except`, range filtering, KPI calculation (average, max, min), report export

**File:** [`experiments/exp11_data_pipeline.py`](experiments/exp11_data_pipeline.py)

**Run:**

```bash
python experiments/exp11_data_pipeline.py
```

<details>
<summary>View code</summary>

```python
# Experiment 11: End-to-End Automated Data Processing & Reporting Pipeline
import csv
# 1. Create input dataset
with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Temperature", "Humidity"])
    writer.writerows([
        [30, 60],
        [35, 65],
        [28, 55],
        ["abc", 70],
        [32, 62]
    ])
# 2. Read and validate data
temperature = []
humidity = []
with open("data.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            t = float(row["Temperature"])
            h = float(row["Humidity"])
            if 0 <= t <= 100 and 0 <= h <= 100:
                temperature.append(t)
                humidity.append(h)
        except ValueError:
            print("Invalid record skipped:", row)
# 3. Calculate key metrics
avg_temp = sum(temperature) / len(temperature)
max_temp = max(temperature)
min_temp = min(temperature)
avg_humidity = sum(humidity) / len(humidity)
# 4. Export summary report
with open("report.txt", "w") as file:
    file.write("DATA AUTOMATION SUMMARY REPORT\n")
    file.write("--------------------------------\n")
    file.write("Valid Records: " + str(len(temperature)) + "\n")
    file.write("Average Temperature: " + str(round(avg_temp, 2)) + "\n")
    file.write("Maximum Temperature: " + str(max_temp) + "\n")
    file.write("Minimum Temperature: " + str(min_temp) + "\n")
    file.write("Average Humidity: " + str(round(avg_humidity, 2)) + "\n")
# 5. Display results
print("\nDATA AUTOMATION REPORT")
print("Valid Records:", len(temperature))
print("Average Temperature:", round(avg_temp, 2))
print("Maximum Temperature:", max_temp)
print("Minimum Temperature:", min_temp)
print("Average Humidity:", round(avg_humidity, 2))
print("\nReport generated successfully!")
```

</details>

**Expected output:**

```text
Invalid record skipped: {'Temperature': 'abc', 'Humidity': '70'}

DATA AUTOMATION REPORT
Valid Records: 4
Average Temperature: 31.25
Maximum Temperature: 35.0
Minimum Temperature: 28.0
Average Humidity: 60.5

Report generated successfully!
```

**Result / Conclusion:** An end-to-end automated data pipeline was built and verified, integrating ingestion, validation, statistical computation, and report export to `report.txt`.

## Notes

- Experiments 01–04, 07, and 08 produce console output only (Experiment 08 also creates folders/files as described above).
- Experiments 05, 06, 09, and 11 create intermediate/output files (`raw_data.txt`, `clean_data.txt`, `telemetry.csv`, `data.csv`, `system.log`, `report.txt`) in the working directory.
- Experiment 07 handles the missing-`data.txt` case by default; see its Result note for how to exercise the other exception paths.
- Experiment 10 opens a Matplotlib bar chart window when run interactively.
- Set ordering (Experiment 04) and DataFrame table formatting (Experiment 10) may vary slightly between runs/library versions.

## License

This repository contains lab experiment work for educational purposes.#   C o l l e g e - p y t h o n - p r a c t i c a l - p r a c t i c e - j o u r n e y  
 