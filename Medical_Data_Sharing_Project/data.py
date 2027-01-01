"""Synthetic dataset (Member 1). All patients are fictitious."""

FIELDS = ("patient_id", "name", "age", "blood_group", "diagnosis", "test_result")


def _record(*values):
    return dict(zip(FIELDS, values))


INSTITUTIONS = {
    "Hospital A": [
        _record("A001", "Patient One", 45, "A+", "Diabetes", "Glucose: 1.80 g/L"),
        _record("A002", "Patient Two", 32, "O+", "Anemia", "Hemoglobin: 9.5 g/dL"),
    ],
    "Hospital B": [
        _record("B001", "Patient Three", 60, "B+", "Hypertension", "Blood pressure: 160/95 mmHg"),
        _record("B002", "Patient Four", 27, "AB+", "Normal", "Glucose: 0.90 g/L"),
    ],
    "Laboratory C": [
        _record("C001", "Patient Five", 51, "O-", "Diabetes", "Glucose: 1.65 g/L"),
        _record("C002", "Patient Six", 39, "A-", "Anemia", "Hemoglobin: 10.1 g/dL"),
    ],
}
