"""AI 1 — ChatGPT-ийн эхний prompt-оор үүсгэсэн тестүүд."""

import pytest
import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [(0, "F"), (59.99, "F"), (60, "D"), (69.99, "D"),
     (70, "C"), (80, "B"), (90, "A"), (100, "A")],
)
def test_grade_thresholds(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_grade_rejects_out_of_range_values(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_uses_letter_grade_points():
    assert calc.gpa([95, 85, 75, 65, 55]) == 2.0


def test_empty_gpa_is_invalid():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation", "expected"),
    [(3.8, 15, False, 100), (3.4, 12, False, 70),
     (3.0, 10, False, 50), (4.0, 20, True, 0)],
)
def test_scholarship_rules(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


def test_total_score_adds_valid_components():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


def test_total_score_rejects_lab_score_above_forty():
    with pytest.raises(ValueError):
        calc.total_score(0, 41, 0, 0, 0)
