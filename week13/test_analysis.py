from pathlib import Path

import pandas as pd

from analysis import 정제, 반별평균


DATA_DIR = Path(__file__).parent
scores = 정제(pd.read_csv(DATA_DIR / "scores_2026.csv"))
mini = 정제(pd.read_csv(DATA_DIR / "mini.csv"))


def test_scores_2026_has_100_clean_rows():
    assert len(scores) == 100


def test_clean_scores_have_only_two_classes():
    assert set(scores["반"]) == {"1반", "2반"}


def test_class_score_sums_equal_total_score_sum():
    class_sums = scores.groupby("반")["점수"].sum()
    assert class_sums.sum() == scores["점수"].sum() == 7484.0


def test_mini_class_1_average_is_80():
    averages = 반별평균(mini)
    assert averages.loc["1반", "mean"] == 80.0
