# Data Analytics & Visualization Practicals

MCA Semester 3 Python coursework using IPL match datasets to explore data preparation, statistical analysis and visualization.

## Practical index

| Exercise | Topic |
| --- | --- |
| [1](Practical%201/) | Dataset exploration and descriptive statistics |
| [2](Practical%202/) | Duplicate removal and data cleaning |
| [3](Practical%203/) | Missing values and text/date transformation |
| [4](Practical%204/) | Encoding, normalization and standardization |
| [5](Practical%205/) | Data joins and summary statistics |
| [6](Practical%206/) | Correlation and scatter plots |
| [7](Practical%207/) | Independent t-test and chi-square test |
| [8](Practical%208/) | Bar, pie, histogram, line and scatter charts |

## Run locally

Create an isolated Python environment and install the libraries imported by the scripts:

```bash
python -m venv .venv
# Activate the environment for your operating system
python -m pip install pandas scikit-learn matplotlib scipy
cd "Practical 1"
python practical1.py
```

Run each script from its own directory so relative CSV paths resolve. Some exercises write cleaned CSV files or open plot windows. Keep original datasets backed up. Dataset provenance and numerical results have not been independently validated; use these examples for learning rather than production analysis.
