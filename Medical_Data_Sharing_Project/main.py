"""Main menu: run with  python main.py"""
import json

import metrics
import scenarios
from data import INSTITUTIONS

MENU = """
=== MEDICAL DATA SHARING SIMULATION ===
1. Centralized sharing
2. Limited data exchange
3. Sharing results only
4. Comparison table
0. Exit"""

SCENARIOS = {
    "1": ("Centralized", scenarios.centralized),
    "2": ("Limited", scenarios.limited),
    "3": ("Results only", scenarios.results_only),
}


def run(choice):
    label, function = SCENARIOS[choice]
    payloads = function(INSTITUTIONS)
    print(f"\n--- {label} ---")
    for name, payload in payloads.items():
        print(f"\n{name} sends {metrics.volume_bytes(payload)} bytes:")
        for item in payload if isinstance(payload, list) else [payload]:
            print("  " + json.dumps(item, ensure_ascii=False))
    print(f"\nTotal transferred: {metrics.total_volume(payloads)} bytes")
    if choice == "3":
        total, counts = scenarios.aggregate(payloads)
        print(f"Global result: {total} patients, {counts}")
        if any(p["number_of_patients"] < 5 for p in payloads.values()):
            print("WARNING: some statistics are based on fewer than 5 patients.")


def compare():
    results = {label: f(INSTITUTIONS) for label, f in SCENARIOS.values()}
    print("\n" + metrics.format_table(metrics.summarize(results)))


def main():
    try:
        scenarios.validate(INSTITUTIONS)
    except ValueError as error:
        print(f"Dataset error: {error}")
        return
    while True:
        print(MENU)
        try:
            choice = input("Your choice: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            return
        if choice == "0":
            print("Goodbye.")
            return
        if choice in SCENARIOS:
            run(choice)
        elif choice == "4":
            compare()
        else:
            print("Invalid choice. Enter a number from 0 to 4.")


if __name__ == "__main__":
    main()
