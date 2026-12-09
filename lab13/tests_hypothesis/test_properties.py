"""calc.py-ийн шаардлагыг олон төрлийн оролтоор шалгах нь."""

import pytest
from hypothesis import assume, given, strategies as st

import calc


GRADE_LETTERS = {"A", "B", "C", "D", "F"}


# Гаралтын олонлог: зөв оноо бүр зөвшөөрөгдсөн үсгийн аль нэгийг буцаана.
@given(score=st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False))
def test_letter_grade_returns_only_a_valid_letter(score):
    assert calc.letter_grade(score) in GRADE_LETTERS


# Алдааны гэрээ: зөвшөөрсөн мужаас гаднах оноог хүлээж авах ёсгүй.
@given(score=st.one_of(
    st.floats(min_value=-100, max_value=-0.0001, allow_nan=False, allow_infinity=False),
    st.floats(min_value=100.0001, max_value=200, allow_nan=False, allow_infinity=False),
))
def test_letter_grade_rejects_scores_outside_0_to_100(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# Муж/инвариант: хоосон биш, зөв онооны жагсаалтын голч 0-4 байна.
@given(scores=st.lists(
    st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False),
    min_size=1,
    max_size=30,
))
def test_gpa_stays_inside_0_to_4(scores):
    result = calc.gpa(scores)
    assert 0 <= result <= 4


# Алдааны гэрээ: хоосон жагсаалтад голч тооцох боломжгүй.
def test_gpa_rejects_an_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


# Инвариант: сахилгын зөрчил байвал тэтгэлэг 0.
@given(
    gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False),
    credits=st.integers(min_value=0, max_value=80),
)
def test_scholarship_is_zero_when_there_is_a_violation(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


# Монотон чанар: GPA өсөхөд тэтгэлэг буурах ёсгүй.
@given(
    lower=st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False),
    upper=st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False),
)
def test_scholarship_does_not_drop_when_gpa_increases(lower, upper):
    assume(lower <= upper)
    assert calc.scholarship(lower, 15, False) <= calc.scholarship(upper, 15, False)


# Муж/инвариант: хүчинтэй задаргааны нийлбэр 0-100 дотор байх ёстой.
@given(
    att=st.integers(min_value=0, max_value=10),
    lab=st.integers(min_value=0, max_value=40),
    quiz1=st.integers(min_value=0, max_value=10),
    quiz2=st.integers(min_value=0, max_value=10),
    exam=st.integers(min_value=0, max_value=30),
)
def test_total_score_for_valid_components_is_between_0_and_100(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == att + lab + quiz1 + quiz2 + exam
    assert 0 <= result <= 100


# Алдааны гэрээ: лабын оноо 0-40-өөс гадуур бол ValueError өгөх ёстой.
# Мужийг зориуд өргөн авсан учир 40-өөс хойших утга ч туршигдана.
@given(lab=st.integers(min_value=-5, max_value=60).filter(lambda value: value < 0 or value > 40))
def test_total_score_rejects_lab_outside_0_to_40(lab):
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)


# Метаморф шинж: ирцийн оноог нэгээр нэмэхэд нийт оноо нэгээр нэмэгдэнэ.
@given(
    att=st.integers(min_value=0, max_value=9),
    lab=st.integers(min_value=0, max_value=40),
    quiz1=st.integers(min_value=0, max_value=10),
    quiz2=st.integers(min_value=0, max_value=10),
    exam=st.integers(min_value=0, max_value=30),
)
def test_total_score_attendance_increment_adds_one(att, lab, quiz1, quiz2, exam):
    before = calc.total_score(att, lab, quiz1, quiz2, exam)
    after = calc.total_score(att + 1, lab, quiz1, quiz2, exam)
    assert after == before + 1
