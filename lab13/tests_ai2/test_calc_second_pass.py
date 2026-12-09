"""AI 2 — тусдаа дараагийн prompt-оор үүсгэсэн нэмэлт тестүүд."""

import pytest
import calc


@pytest.mark.parametrize(
    ("scores", "expected"),
    [([90], 4.0), ([80, 70], 2.5), ([100, 0], 2.0), ([60, 60, 60], 1.0)],
)
def test_gpa_examples(scores, expected):
    assert calc.gpa(scores) == expected


@pytest.mark.parametrize("gpa_val, credits", [(-0.1, 15), (4.1, 15), (3.5, -1)])
def test_scholarship_rejects_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_violation_takes_priority_over_high_gpa():
    assert calc.scholarship(4.0, 30, True) == 0


@pytest.mark.parametrize("lab", [-1, 41, 50, 51])
def test_lab_component_must_not_exceed_specification(lab):
    with pytest.raises(ValueError):
        calc.total_score(5, lab, 5, 5, 15)


def test_total_score_accepts_upper_valid_boundaries():
    assert calc.total_score(10, 40, 10, 10, 30) == 100
