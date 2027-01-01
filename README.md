# Security_and_priavacy_project-

# Medical Data Sharing Between Healthcare Institutions

A Python-based simulation of medical data exchange between three healthcare institutions.

## Project Overview

This project compares three approaches to sharing synthetic medical data while examining data volume and privacy implications.

The simulated institutions are:
- Hospital A
- Hospital B
- Laboratory C

The dataset contains six synthetic patient records.

## Sharing Scenarios

### 1. Centralized Sharing
Transfers complete patient records, including all available fields.

### 2. Limited Data Exchange
Transfers only:
- Pseudonymous patient ID
- Test result

Pseudonyms are generated using HMAC-SHA256 with institution-specific secret keys.

### 3. Sharing Results Only
Transfers aggregate statistics:
- Number of patients
- Diagnosis counts

A warning is displayed when an institution's dataset contains fewer than five patients.

## Project Structure

```text
Security_and_priavacy_project-/
├── data.py
├── main.py
├── metrics.py
├── scenarios.py
├── test_project.py
├── test_scenarios.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3.10 or newer
- pip

## Installation

Clone the repository:

```bash
git clone https://github.com/fergagchahinez-gif/Security_and_priavacy_project-.git
cd Security_and_priavacy_project-
```

Install the test dependency:

```bash
python -m pip install -r requirements.txt
```

## Run the Simulation

```bash
python main.py
```

Choose an option from the menu:

1. Centralized sharing
2. Limited data exchange
3. Sharing results only
4. Comparison table
0. Exit

## Run Tests

```bash
python -m pytest --import-mode=importlib -v
```

The project currently includes 23 automated tests.

## Security Notes

- The dataset contains synthetic data only.
- HMAC pseudonymization is not encryption or full anonymization.
- Pseudonyms use a truncated 10-character hexadecimal digest.
- Institution keys are generated locally and stored in `institution_keys.json`.
- Never upload `institution_keys.json` to GitHub.
- The small-group warning is a basic privacy safeguard, not a guarantee against re-identification.

This project is an educational simulation and is not intended for production healthcare systems.

## Authors

Student project – Security and Privacy  
Ferhat Abbas University Sétif 1









// How to run the project 
git clone https://github.com/fergagchahinez-gif/Security_and_priavacy_project-.git
cd Security_and_priavacy_project-
python -m pip install -r requirements.txt
python main.py
// tests
python -m pytest --import-mode=importlib -v
