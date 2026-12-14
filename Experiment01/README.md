# Experiment 01: Signal Threshold Classification using Control Flow

**Aim (CO1):** To write Python programs demonstrating control flow structures (`if-else`, `for`, `while`) for signal threshold classification.

**Key concepts:** `if-else` branching, `for` loops, `while` loops, `break`, lists, type hints

**File:** [`experiment01.py`](experiment01.py)

## Overview

This experiment demonstrates a simple signal classification system built entirely with Python control-flow constructs. A signal value is compared against a fixed threshold:

- Value **>= threshold** → `HIGH`
- Value **< threshold** → `LOW`

The program is organized as three progressive blocks that increase in complexity: a single classification, batch classification of a list, and condition-controlled monitoring of a stream with early exit.

## Architecture Diagram

```mermaid
flowchart TD
    subgraph Config["1. Configuration Layer"]
        T["threshold = 5.0<br/>(global rule)"]
    end

    subgraph Data["2. Data Layer (hardcoded inputs)"]
        D1["single_signal = 7.2"]
        D2["signal_list = [2.1, 5.0, 8.4, 3.9, 6.5]"]
        D3["stream_readings = [1.5, 2.8, 4.2, 6.1, 7.5]"]
    end

    subgraph Logic["3. Processing / Control-Flow Layer"]
        E1["Experiment 1<br/>Single Signal<br/>if-else branch"]
        E2["Experiment 2<br/>Signal List<br/>for loop + if-else"]
        E3["Experiment 3<br/>Monitoring Stream<br/>while loop + if-else + break"]
    end

    subgraph Output["4. Output Layer"]
        O["Console output via print()<br/>HIGH / LOW classification"]
    end

    T --> E1
    T --> E2
    T --> E3
    D1 --> E1
    D2 --> E2
    D3 --> E3
    E1 --> O
    E2 --> O
    E3 --> O
```

## Detailed Control-Flow Diagram

```mermaid
flowchart TD
    A["Start"] --> B["Read a signal value"]
    B --> C{"value >= threshold (5.0) ?"}
    C -- "Yes" --> D["Classify as HIGH"]
    C -- "No" --> E["Classify as LOW"]
    D --> F["Print result"]
    E --> F
    F --> G{"More values to process?"}
    G -- "Yes: for loop" --> B
    G -- "Yes: while loop, index += 1" --> B
    G -- "Threshold reached: break" --> H["Stop monitoring"]
    G -- "No values remain" --> H
    H --> I["End"]
```

## How the Architecture Works

The overall data flow is: **Input value → compare against threshold → branch into HIGH or LOW → print the result**, with loops handling repetition and `break` handling early exit.

Python executes the script top-to-bottom as a single procedural flow. There are no functions, classes, or modules — configuration, data, processing, and output are all in one file, driven by the shared global `threshold`.

### 1. Configuration Layer

`threshold: float = 5.0` is defined once at the top and used by every experiment. Changing this single value changes the behavior of the entire program.

### 2. Data Layer

Each experiment defines its own hardcoded input: `single_signal` (one value), `signal_list` (a fixed batch), and `stream_readings` (a simulated live stream). Type hints (`float`, `list[float]`, `int`) document the intended types but are not enforced at runtime.

### 3. Processing / Control-Flow Layer

| Block | Construct | Traversal Strategy | Termination |
|-------|-----------|-------------------|-------------|
| Experiment 1 — Single Signal | `if-else` | One value, no loop | After one comparison |
| Experiment 2 — Signal List | `for` loop over a list, containing the same `if-else` | Automatic — Python advances through each element | When the list is exhausted |
| Experiment 3 — Monitoring Stream | `while` loop with manual `index`, containing `if-else` and `break` | Manual — `index += 1` advances each iteration | When a value reaches the threshold (`break`), or the list ends |

Experiment 3 differs in purpose from Experiment 2: instead of classifying every value, it monitors readings only until the first HIGH value is found. In the sample data it stops at `6.1`, so `7.5` is never evaluated.

### 4. Output Layer

All results are reported immediately via `print()` as the values are processed. There is no separate storage, logging, or reporting step — computation and output are intertwined.

## Sample Output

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

### Screenshot

![Experiment 01 execution screenshot](assets/Experiment01.jpeg)

## Design Notes and Limitations

- **Duplicated logic:** The threshold comparison is repeated in all three blocks. Extracting it into a single `classify(value)` function would remove duplication and make the rule easier to change or test.
- **Global state and hardcoded data:** Everything depends on the global `threshold` and literal input values. A production version would load signals from a file, sensor, or stream and pass the threshold as a parameter or configuration.
- **Output coupling:** Printing is mixed directly into the processing logic. Returning values (or logging) would decouple classification from presentation.
- **Strength:** The top-to-bottom progression — branching, then iteration, then condition-controlled iteration with early exit — makes each control-flow concept easy to follow in isolation.

## Result / Conclusion

Control flow structures (`if-else`, `for`, and `while`) were successfully implemented to classify discrete signal samples and detect threshold crossings.

## How to Run

```bash
python experiment01.py
```
