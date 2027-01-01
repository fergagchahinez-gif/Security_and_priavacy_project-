"""The three sharing scenarios. Each returns what every institution transmits."""
import hashlib
import hmac
import secrets
import json

from pathlib import Path
from collections import Counter

from data import FIELDS
KEY_FILE = Path(__file__).with_name("institution_keys.json")
def load_institution_keys():
    """Load existing keys or generate them once."""

    if KEY_FILE.exists():
        with open(KEY_FILE, "r", encoding="utf-8") as file:
            stored_keys = json.load(file)

        return {
            name: bytes.fromhex(key)
            for name, key in stored_keys.items()
        }

    keys = {
        "Hospital A": secrets.token_bytes(32),
        "Hospital B": secrets.token_bytes(32),
        "Laboratory C": secrets.token_bytes(32),
    }

    stored_keys = {
        name: key.hex()
        for name, key in keys.items()
    }

    with open(KEY_FILE, "x", encoding="utf-8") as file:
        json.dump(stored_keys, file, indent=4)

    return keys
def validate(institutions):
    """Stop early with a clear message if the dataset is malformed."""
    if not institutions:
        raise ValueError("No institution found in the dataset.")
    seen = set()
    for name, records in institutions.items():
        if not records:
            raise ValueError(f"{name} has no patient records.")
        for record in records:
            missing = [f for f in FIELDS if record.get(f) in (None, "")]
            if missing:
                raise ValueError(f"{name}: missing field(s) {', '.join(missing)}.")
            if record["patient_id"] in seen:
                raise ValueError(f"Duplicate patient_id: {record['patient_id']}.")
            seen.add(record["patient_id"])


def centralized(institutions):
    """Scenario 1: complete records are copied to a central server."""
    return {name: [dict(r) for r in records] for name, records in institutions.items()}


def pseudonym(patient_id, key):
    return hmac.new(key, patient_id.encode(), hashlib.sha256).hexdigest()[:10]


def limited(institutions):
    """Scenario 2: only a pseudonym and the test result are sent."""

    institution_keys = load_institution_keys()
    payloads = {}

    for name, records in institutions.items():

        if name not in institution_keys:
            raise ValueError(f"No secret key configured for {name}.")

        key = institution_keys[name]

        payloads[name] = [
            {
                "pseudo_id": pseudonym(r["patient_id"], key),
                "test_result": r["test_result"]
            }
            for r in records
        ]

    return payloads


def results_only(institutions):
    """Scenario 3: only local statistics are sent."""
    return {
        name: {
            "number_of_patients": len(records),
            "diagnosis_counts": dict(Counter(r["diagnosis"] for r in records)),
        }
        for name, records in institutions.items()
    }


def aggregate(payloads):
    total, counts = 0, Counter()
    for stats in payloads.values():
        total += stats["number_of_patients"]
        counts.update(stats["diagnosis_counts"])
    return total, dict(counts)
