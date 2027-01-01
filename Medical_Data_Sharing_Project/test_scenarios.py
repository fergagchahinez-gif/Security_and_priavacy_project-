
"""Tests for the three medical data-sharing scenarios."""

import copy
import re
import pytest

import scenarios
import metrics
from data import INSTITUTIONS, FIELDS


# 1. DATASET VALIDATION

def test_dataset_is_valid():
    scenarios.validate(INSTITUTIONS)


def test_dataset_contains_six_patients():
    total = sum(len(records) for records in INSTITUTIONS.values())
    assert total == 6


def test_duplicate_patient_id_is_rejected():
    invalid_data = {
        "Hospital A": [
            dict(INSTITUTIONS["Hospital A"][0]),
            dict(INSTITUTIONS["Hospital A"][0])
        ]
    }
    with pytest.raises(ValueError, match="Duplicate"):
        scenarios.validate(invalid_data)


def test_missing_field_is_rejected():
    invalid_record = dict(INSTITUTIONS["Hospital A"][0])
    del invalid_record["name"]

    invalid_data = {"Hospital A": [invalid_record]}

    with pytest.raises(ValueError, match="missing field"):
        scenarios.validate(invalid_data)


# 2. CENTRALIZED SHARING

def test_centralized_transfers_all_records():
    payloads = scenarios.centralized(INSTITUTIONS)
    total = sum(len(records) for records in payloads.values())
    assert total == 6


def test_centralized_transfers_all_fields():
    payloads = scenarios.centralized(INSTITUTIONS)

    for records in payloads.values():
        for record in records:
            assert set(record.keys()) == set(FIELDS)


def test_centralized_does_not_modify_original_data():
    original = copy.deepcopy(INSTITUTIONS)
    scenarios.centralized(INSTITUTIONS)
    assert INSTITUTIONS == original


# 3. LIMITED DATA EXCHANGE

def test_limited_transfers_only_required_fields():
    payloads = scenarios.limited(INSTITUTIONS)
    expected_fields = {"pseudo_id", "test_result"}

    for records in payloads.values():
        for record in records:
            assert set(record.keys()) == expected_fields


def test_limited_pseudonyms_are_valid():
    payloads = scenarios.limited(INSTITUTIONS)

    for records in payloads.values():
        for record in records:
            assert re.fullmatch(r"[0-9a-f]{10}", record["pseudo_id"])


def test_limited_preserves_test_results():
    payloads = scenarios.limited(INSTITUTIONS)

    for name, records in INSTITUTIONS.items():
        transmitted = payloads[name]

        for original, sent in zip(records, transmitted):
            assert sent["test_result"] == original["test_result"]


def test_limited_does_not_modify_original_data():
    original = copy.deepcopy(INSTITUTIONS)
    scenarios.limited(INSTITUTIONS)
    assert INSTITUTIONS == original


# 4. RESULTS ONLY

def test_results_only_transfers_statistics():
    payloads = scenarios.results_only(INSTITUTIONS)

    for stats in payloads.values():
        assert set(stats.keys()) == {
            "number_of_patients",
            "diagnosis_counts"
        }


def test_results_only_does_not_send_patient_records():
    payloads = scenarios.results_only(INSTITUTIONS)

    for stats in payloads.values():
        assert "patient_id" not in stats
        assert "name" not in stats
        assert "test_result" not in stats
        assert "age" not in stats


def test_global_aggregation():
    payloads = scenarios.results_only(INSTITUTIONS)
    total, counts = scenarios.aggregate(payloads)

    assert total == 6
    assert counts == {
        "Diabetes": 2,
        "Anemia": 2,
        "Hypertension": 1,
        "Normal": 1
    }


# 5. DATA TRANSFER METRICS

def test_expected_transfer_volumes():
    centralized = scenarios.centralized(INSTITUTIONS)
    limited = scenarios.limited(INSTITUTIONS)
    results = scenarios.results_only(INSTITUTIONS)

    assert metrics.total_volume(centralized) == 860
    assert metrics.total_volume(limited) == 407
    assert metrics.total_volume(results) == 229


def test_patient_level_values():
    centralized = scenarios.centralized(INSTITUTIONS)
    limited = scenarios.limited(INSTITUTIONS)
    results = scenarios.results_only(INSTITUTIONS)

    assert metrics.patient_values(centralized) == 36
    assert metrics.patient_values(limited) == 12
    assert metrics.patient_values(results) == 0


# 6. FINAL TEST

def test_all_scenarios_preserve_original_dataset():
    original = copy.deepcopy(INSTITUTIONS)

    scenarios.centralized(INSTITUTIONS)
    scenarios.limited(INSTITUTIONS)
    scenarios.results_only(INSTITUTIONS)

    assert INSTITUTIONS == original
