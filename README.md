# 🐍 College Python Practical — Practice Journey

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Course Outcome](https://img.shields.io/badge/CO1-Control%20Flow%20%7C%20Functions-brightgreen)
![License](https://img.shields.io/badge/License-Educational-lightgrey)

A collection of Python lab experiments for Electronics & Communication Engineering (ECE) — building foundational programming skills through control flow, functions, and ECE circuit calculations. Each experiment in this repository is a **self-contained folder** with its own script, detailed README (aim, architecture diagrams, code explanation, and sample output), and an execution screenshot.

> 📌 **Currently included:** Experiment 01 and Experiment 02. More experiments will be added to this repository as the lab progresses.

## 📑 Table of Contents

- [Repository Structure](#repo-structure)
- [Experiments Index](#experiments-index)
- [Experiment 01 — Signal Threshold Classification using Control Flow](#experiment-01--signal-threshold-classification-using-control-flow)
- [Experiment 02 — ECE Circuit Metrics using Functions and Lambda](#experiment-02--ece-circuit-metrics-using-functions-and-lambda)
- [How to Run](#how-to-run)
- [Prerequisites](#prerequisites)
- [License](#license)

## <a id="repo-structure"></a>📁 Repository Structure

```text
College-python-practical-practice-journey/
├── README.md
├── Experiment01/
│   ├── experiment01.py      # Signal Threshold Classification using Control Flow
│   ├── README.md            # Detailed documentation & diagrams
│   └── assets/
│       └── Experiment01.jpeg  # Execution screenshot
└── Experiment02/
    ├── experiment02.py      # ECE Circuit Metrics using Functions and Lambda
    ├── README.md            # Detailed documentation & diagrams
    └── assets/
        └── Experiment02.png   # Execution screenshot
```

## <a id="experiments-index"></a>🧪 Experiments Index

| No. | Experiment | Folder / Script | CO | Key Concepts | Detailed README |
|-----|------------|-----------------|----|--------------|-----------------|
| 01 | Signal Threshold Classification using Control Flow | [`Experiment01/experiment01.py`](Experiment01/experiment01.py) | CO1 | `if-else` branching, `for` loops, `while` loops, `break`, lists, type hints | [Experiment01/README.md](Experiment01/README.md) |
| 02 | ECE Circuit Metrics using Functions and Lambda | [`Experiment02/experiment02.py`](Experiment02/experiment02.py) | CO1 | User-defined functions (`def`), lambda expressions, `math` module (`math.pi`, `math.sqrt()`), `round()` | [Experiment02/README.md](Experiment02/README.md) |

---

## Experiment 01 — Signal Threshold Classification using Control Flow

**Aim (CO1):** To write Python programs demonstrating control flow structures (`if-else`, `for`, `while`) for signal threshold classification.

**Key concepts:** `if-else` branching · `for` loops · `while` loops · `break` · lists · type hints

A signal value is compared against a fixed threshold (`5.0`): values `>= threshold` are classified as **HIGH**, values below it as **LOW**. The script demonstrates this in three progressive blocks — a single `if-else` check, batch classification with a `for` loop, and stream monitoring with a `while` loop that stops (`break`) at the first threshold crossing.

**📄 Detailed documentation (diagrams, architecture, design notes):** [Experiment01/README.md](Experiment01/README.md)

**Run:**

```bash
python Experiment01/experiment01.py
```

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

![Experiment 01 execution screenshot](Experiment01/assets/Experiment01.jpeg)

---

## Experiment 02 — ECE Circuit Metrics using Functions and Lambda

**Aim (CO1):** To develop modular Python scripts using functions and lambda expressions to calculate ECE circuit metrics (power dissipation, resonant frequency, cutoff frequency).

**Key concepts:** User-defined functions (`def`) · lambda expressions · `math` module (`math.pi`, `math.sqrt()`) · rounding with `round()`

The script defines reusable functions for four fundamental circuit quantities — power `P = V × I`, resonant frequency `fr = 1 / (2π√(LC))`, cutoff frequency `fc = 1 / (2πRC)`, and voltage `V = I × R` (via a lambda) — then calls them with sample values.

**📄 Detailed documentation (diagrams, architecture, design notes):** [Experiment02/README.md](Experiment02/README.md)

**Run:**

```bash
python Experiment02/experiment02.py
```

**Expected output:**

```text
ECE CIRCUIT METRICS
Power = 24 Watts
Resonant Frequency = 159.15 Hz
Cutoff Frequency = 15.92 Hz
Voltage = 20 Volts
```

**Result / Conclusion:** Modular user-defined functions and lambda expressions were developed and validated for computing fundamental ECE circuit parameters: power `P = V × I`, resonant frequency `fr = 1 / (2π√(LC))`, cutoff frequency `fc = 1 / (2πRC)`, and voltage `V = I × R`.

![Experiment 02 execution screenshot](Experiment02/assets/Experiment02.png)

---

## <a id="how-to-run"></a>▶️ How to Run

Clone this repository and run any experiment from the repository root:

```bash
# Clone
git clone https://github.com/tejasbargat16-ux/College-python-practical-practice-journey.git
cd College-python-practical-practice-journey

# Experiment 01
python Experiment01/experiment01.py

# Experiment 02
python Experiment02/experiment02.py
```

On Windows, `python` may be available as `py` instead:

```powershell
py Experiment01\experiment01.py
py Experiment02\experiment02.py
```

Each experiment is self-contained — open its folder's `README.md` for the full explanation, architecture/data-flow diagrams, and output screenshot.

## <a id="prerequisites"></a>⚙️ Prerequisites

- Python 3.x
- VS Code (recommended) or any Python IDE / terminal

Both experiments use **only the Python standard library** (`math` in Experiment 02) — no third-party packages are required.

## 📄 License

This repository contains lab experiment work for educational purposes.
