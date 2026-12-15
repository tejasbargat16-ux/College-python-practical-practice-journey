# Experiment 03 — Parsing Simulated Sensor Streams

## Overview

This experiment cleans and parses a simulated sensor data string using Python **Strings, Lists, and Tuples**. A noisy raw string containing sensor readings is cleaned, split into individual packets, converted into structured `(name, value)` tuples, and finally averaged.

**Example input:**

```text
" Temperature:  30.5, Humidity:  65, Pressure: 1012, Temperature: 32.0 "
```

**Example parsed output:**

```text
(('Temperature', 30.5), ('Humidity', 65.0), ('Pressure', 1012.0), ('Temperature', 32.0))
```

## Aim

To implement data manipulation techniques on Python Strings, Lists, and Tuples to clean and parse simulated sensor streams. (CO1)

## Concepts Used

| Concept                       | Where it is used                                                             |
| ----------------------------- | ---------------------------------------------------------------------------- |
| `str.strip()`                 | Removes leading/trailing whitespace from the raw string, keys, and values    |
| `str.replace("  ", "")`       | Removes double spaces from the cleaned string                                |
| `str.split(",")`              | Splits the cleaned string into a list of `Name:Value` packets                |
| `str.split(":")`              | Splits each packet into its key (sensor name) and value parts                |
| `float()`                     | Converts each value string (e.g. `"65"`) into a number (`65.0`)              |
| `list`                        | Holds the raw packets (`sensor_list`) and the parsed records (`values`)      |
| `tuple`                       | Stores the final parsed readings as an immutable collection (`sensor_tuple`) |
| List comprehension            | Extracts just the numeric values: `[value for name, value in sensor_tuple]`  |
| `sum()` / `len()` / `round()` | Computes and rounds the average reading                                      |

## Architecture Diagram

```mermaid
flowchart TD
    subgraph INPUT["1. Input Layer"]
        RAW["data (hardcoded raw string)<br/>' Temperature:  30.5, Humidity:  65, ... '"]
    end

    subgraph CLEAN["2. String Sanitization & Tokenization Layer"]
        NORM["strip() + replace('  ', '')<br/>Trim outer spaces & double spaces"]
        LIST["split(',')<br/>sensor_list (4 packet strings)"]
    end

    subgraph PARSE["3. Parsing & Structuring Layer"]
        LOOP["for item in sensor_list<br/>split(':') → key.strip(), float(value.strip())"]
        TUP["values (list) → tuple(values)<br/>sensor_tuple (immutable records)"]
    end

    subgraph OUT["4. Analysis & Output Layer"]
        DISP["for name, value in sensor_tuple<br/>print(name, '=', value)"]
        AVG["List comprehension + sum() / len()<br/>round(average, 2)"]
        STDOUT["Console Output (stdout)"]
    end

    RAW --> NORM --> LIST --> LOOP --> TUP
    TUP --> DISP --> STDOUT
    TUP --> AVG --> STDOUT
```

## Data-Flow Diagram

```mermaid
flowchart LR
    S0["Raw String<br/>' Temperature:  30.5, Humidity:  65,<br/>Pressure: 1012, Temperature: 32.0 '"]
    S1["Cleaned String<br/>'Temperature:30.5, Humidity:65,<br/>Pressure: 1012, Temperature: 32.0'"]
    S2["sensor_list (list of 4 str)<br/>['Temperature:30.5', ' Humidity:65',<br/>' Pressure: 1012', ' Temperature: 32.0']"]
    S3["sensor_tuple (4 tuples)<br/>(('Temperature', 30.5), ('Humidity', 65.0),<br/>('Pressure', 1012.0), ('Temperature', 32.0))"]
    S4["numbers (list of float)<br/>[30.5, 65.0, 1012.0, 32.0]"]
    O1["Parsed Output<br/>Temperature = 30.5 ..."]
    O2["Average Output<br/>Average Reading = 284.88"]

    S0 -->|"strip() + replace('  ', '')"| S1
    S1 -->|"split(',')"| S2
    S2 -->|"split(':') + float()"| S3
    S3 -->|"iterate pairs"| O1
    S3 -->|"extract values"| S4
    S4 -->|"sum() / 4, round(..., 2)"| O2
```

## How It Works

| Step | Code                                                     | What happens                                                                                  |
| ---- | -------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| 1    | `data.strip()` and `data.replace("  ", "")`              | Removes outer whitespace, then removes the double spaces in the string                        |
| 2    | `data.split(",")`                                        | Splits on commas, producing a list of four `Name:Value` packets                               |
| 3    | `item.split(":")`, `key.strip()`, `float(value.strip())` | Separates each packet into a sensor name and a numeric value, collected as tuples in `values` |
| 4    | `tuple(values)`                                          | Converts the list into an immutable tuple of readings                                         |
| 5    | `for name, value in sensor_tuple:`                       | Prints each parsed reading in a readable `name = value` form                                  |
| 6    | List comprehension + `sum()` / `len()`                   | Averages all numeric values and prints the result rounded to 2 decimals                       |

## Code

[`experiment03.py`](experiment03.py)

```python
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
```

## How to Run

**Requirements:** Python 3.x (standard library only — no external packages).

```bash
python experiment03.py
```

## Expected Output

```text
Cleaned Sensor Data:
Temperature:30.5, Humidity:65, Pressure: 1012, Temperature: 32.0

Sensor List:
['Temperature:30.5', ' Humidity:65', ' Pressure: 1012', ' Temperature: 32.0']

Sensor Readings:
(('Temperature', 30.5), ('Humidity', 65.0), ('Pressure', 1012.0), ('Temperature', 32.0))

Parsed Sensor Data:
Temperature = 30.5
Humidity = 65.0
Pressure = 1012.0
Temperature = 32.0

Average Reading = 284.88
```

### Screenshot

![Experiment 03 execution screenshot](assets/experiment03.png)

## Understanding the Output

- **Cleaning only removes double spaces.** `replace("  ", "")` removes the two-space gaps after `Temperature:` and `Humidity:`, but single spaces elsewhere (e.g. after commas) remain — which is why most items in `Sensor List` start with a space. This causes no problem because `key.strip()` and `value.strip()` clean each part during parsing.
- **Every value becomes a float.** `Humidity` is entered as `65`, but is stored as `65.0` because of the `float()` conversion.
- **Average calculation:** `(30.5 + 65.0 + 1012.0 + 32.0) / 4 = 1139.5 / 4 = 284.875`, printed as `284.88` after rounding.
- **Note:** this average mixes different units (temperature, humidity, and pressure), so it demonstrates the arithmetic rather than a physically meaningful statistic. A stricter implementation would average repeated readings of the same sensor separately.

## Result / Conclusion

String manipulation methods along with Lists and Tuples were effectively applied to sanitize and structure simulated sensor streams.

## Limitations and Possible Improvements

- The sensor data is hardcoded; reading packets from a real serial/UART source or a file would make the program reusable.
- Malformed packets (no colon, or a non-numeric value) would unpack or convert incorrectly and raise an error — wrapping the parsing loop in `try`/`except` would skip bad packets gracefully.
- `replace("  ", "")` only handles double spaces; using `" ".join(data.split())` would normalize all whitespace runs.
- Grouping readings by sensor name before averaging would produce meaningful per-sensor statistics.

## Repository Structure

```text
Experiment03/
├── assets/
│   └── experiment03.png  # Execution output screenshot
├── experiment03.py       # Experiment 03 program
└── README.md             # This file
```
