"""Data Transfer Volume Calculator and Results Table (Member 3)."""
import json

from data import FIELDS


def volume_bytes(payload):
    """Size of one message: UTF-8 encoded JSON."""
    return len(json.dumps(payload, ensure_ascii=False).encode("utf-8"))


def total_volume(payloads):
    return sum(volume_bytes(p) for p in payloads.values())


def patient_values(payloads):
    """Number of patient-level values transmitted (statistics are not counted)."""
    return sum(len(r) for p in payloads.values() if isinstance(p, list) for r in p)


def _sends(payloads, field):
    return any(field in r for p in payloads.values() if isinstance(p, list) for r in p)


def summarize(results):
    """results: {scenario label: payloads}. The first entry is the reference."""
    reference = total_volume(next(iter(results.values())))
    rows = []
    for label, payloads in results.items():
        size = total_volume(payloads)
        rows.append({
            "Scenario": label,
            "Bytes": size,
            "Reduction": f"{100 * (1 - size / reference):.1f}%",
            "Patient values": patient_values(payloads),
            "Name": "Yes" if _sends(payloads, FIELDS[1]) else "No",
            "Real ID": "Yes" if _sends(payloads, FIELDS[0]) else "No",
            "Diagnosis": "Yes" if _sends(payloads, "diagnosis") else "No",
            "Results": "Yes" if _sends(payloads, "test_result") else "No",
        })
    return rows


def format_table(rows):
    headers = list(rows[0])
    widths = [max(len(h), *(len(str(r[h])) for r in rows)) for h in headers]
    line = "+".join("-" * (w + 2) for w in widths)
    fmt = lambda values: "|".join(f" {str(v):<{w}} " for v, w in zip(values, widths))
    return "\n".join([line, fmt(headers), line, *(fmt(r.values()) for r in rows), line])
