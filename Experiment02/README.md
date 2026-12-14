# Experiment 02: ECE Circuit Metrics using Functions and Lambda

**Aim (CO1):** To develop modular Python scripts using functions and lambda expressions to calculate ECE circuit metrics (power dissipation, resonant frequency, cutoff frequency).

**Key concepts:** User-defined functions (`def`), lambda expressions, `math` module (`math.pi`, `math.sqrt()`), rounding with `round()`

**File:** [`experiment02.py`](experiment02.py)

## Overview

[experiment02.py](experiment02.py) calculates and prints four basic electrical / circuit quantities in Python:

- **Power** — `P = V × I`
- **Resonant frequency** — `fr = 1 / (2π√(LC))`
- **Cutoff frequency** — `fc = 1 / (2πRC)`
- **Voltage** — `V = I × R` (Ohm's law)

It is a small procedural script with reusable calculation functions defined at the top and a main execution block at the bottom that supplies hardcoded values, calls the functions, and prints the results.

## Architecture Diagram

```mermaid
flowchart TD
    subgraph LIB["1. Library Layer"]
        M["import math<br/>π, sqrt()"]
    end

    subgraph FUNCS["2. Function / Formula Layer (definitions only — not executed yet)"]
        PF["power(v, i)<br/>return v * i"]
        RF["resonant_frequency(L, C)<br/>return 1 / (2 * math.pi * sqrt(L*C))"]
        CF["cutoff_frequency(R, C)<br/>return 1 / (2 * math.pi * R * C)"]
        VL["voltage = lambda i, r: i * r<br/>(anonymous function, Ohm's law)"]
    end

    subgraph DATA["3. Data Layer (hardcoded inputs in main block)"]
        D1["v = 12, i = 2"]
        D2["L = 0.01, C = 0.0001"]
        D3["R = 1000, C = 0.00001<br/>(C reassigned)"]
        D4["voltage(2, 10) — literal args"]
    end

    subgraph MAIN["4. Main Execution Layer (top-to-bottom)"]
        P1["print Power"]
        P2["print Resonant Frequency<br/>rounded to 2 decimals"]
        P3["print Cutoff Frequency<br/>rounded to 2 decimals"]
        P4["print Voltage"]
    end

    M --> RF
    M --> CF

    D1 --> P1
    PF --> P1
    D2 --> P2
    RF --> P2
    D3 --> P3
    CF --> P3
    D4 --> P4
    VL --> P4

    P1 --> SEQ["Sequential execution:<br/>Power → Resonant → Cutoff → Voltage"]
    P2 --> SEQ
    P3 --> SEQ
    P4 --> SEQ
```

## Data-Flow Diagram

```mermaid
flowchart LR
    subgraph Inputs["Input Values"]
        V["v = 12, i = 2"]
        LC["L = 0.01<br/>C = 0.0001"]
        RC["R = 1000<br/>C = 0.00001"]
        IR["i = 2, r = 10"]
    end

    subgraph Calc["Calculation Functions"]
        FP["power(v, i)<br/>v × i"]
        FR["resonant_frequency(L, C)<br/>1 / (2π√(LC))"]
        FC["cutoff_frequency(R, C)<br/>1 / (2πRC)"]
        FV["voltage(i, r)<br/>i × r"]
    end

    subgraph Out["Output (print)"]
        O1["24 Watts"]
        O2["159.15 Hz"]
        O3["15.92 Hz"]
        O4["20 Volts"]
    end

    V --> FP --> O1
    LC --> FR --> O2
    RC --> FC --> O3
    IR --> FV --> O4
```

## How the Architecture Works

The overall flow is: **define formulas → supply values → call functions → print results**. Python first loads the `math` module, then registers the three `def` functions and the `lambda` without running their bodies. Execution of actual calculations only begins when the main block at the bottom calls each function.

### 1. Library Layer

`import math` brings in `math.pi` and `math.sqrt()`, used by the frequency formulas. The `power()` function and the `voltage` lambda do not depend on any library.

### 2. Function / Formula Layer

| Function | Type | Formula | Inputs | Depends on `math`? |
|----------|------|---------|--------|--------------------|
| `power(v, i)` | Regular function (`def`) | `v * i` | Voltage, current | No |
| `resonant_frequency(L, C)` | Regular function (`def`) | `1 / (2 * math.pi * math.sqrt(L * C))` | Inductance, capacitance | Yes — `math.pi`, `math.sqrt()` |
| `cutoff_frequency(R, C)` | Regular function (`def`) | `1 / (2 * math.pi * R * C)` | Resistance, capacitance | Yes — `math.pi` |
| `voltage` | Lambda (anonymous function assigned to a name) | `i * r` | Current, resistance | No |

The `voltage` lambda is a compact one-expression version of a normal function — it is equivalent to `def voltage(i, r): return i * r`. It is called the same way: `voltage(2, 10)`.

### 3. Data Layer

All inputs are hardcoded literals in the main block — there is no user input, file reading, or sensor data. Note that `C` is reused: it is first set to `0.0001` for the resonant calculation, then reassigned to `0.00001` for the cutoff calculation. This works because each calculation finishes before `C` changes, though distinct variable names (`C_resonant`, `C_cutoff`) would make the distinction clearer.

### 4. Main Execution Layer

The bottom section runs sequentially:

1. Sets `v` and `i`, calls `power(v, i)`, prints the result in Watts.
2. Sets `L` and `C`, calls `resonant_frequency(L, C)`, rounds to 2 decimal places with `round(..., 2)`, prints in Hz.
3. Sets `R` and reassigns `C`, calls `cutoff_frequency(R, C)`, rounds to 2 decimal places, prints in Hz.
4. Calls `voltage(2, 10)` with literal values and prints the result in Volts.

## Sample Output

```text
ECE CIRCUIT METRICS
Power = 24 Watts
Resonant Frequency = 159.15 Hz
Cutoff Frequency = 15.92 Hz
Voltage = 20 Volts
```

### Screenshot

![Experiment 02 execution screenshot](assets/Experiment02.png)

> Note: screenshot captured from an earlier run prior to fixing comment alignment, `voltage` casing, and output formatting.

## Result / Conclusion

Modular user-defined functions and lambda expressions were developed and validated for computing fundamental ECE circuit parameters: power `P = V × I`, resonant frequency `fr = 1 / (2π√(LC))`, cutoff frequency `fc = 1 / (2πRC)`, and voltage `V = I × R`.

## Design Notes and Limitations

- **Reused variable `C`:** The same name holds two different capacitance values at different points. Using distinct names such as `C_resonant` and `C_cutoff` would be clearer and safer.
- **Lambda vs. `def`:** A lambda is fine for a one-line formula, but named functions are easier to debug, document with docstrings, and test.
- **No input handling:** Values are fixed in the code. Adding `input()` parsing or function parameters driven from outside the script would make it reusable for different circuits.
- **No validation:** Zero or negative values for `R`, `L`, or `C` would cause `ZeroDivisionError` or `ValueError` (for `math.sqrt()` on negative values); a production version would guard against those.
- **Strength:** The separation between formula definitions (top) and the calling main block (bottom) makes the core physics easy to find, reuse, and test independently of the print statements.

## How to Run

```bash
python experiment02.py
```
