import pytest

from bug3_logic import find_max


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([3, 1, 2], 3),
        ([1, 5, 3], 5),
        ([-8, -2, -5], -2),
        ([4, 9, 9], 9),
    ],
)
def test_find_max_returns_largest_score(scores, expected):
    assert find_max(scores) == expected


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([7], 7),
        ([2, 8], 8),
        ([1, 4, 10], 10),
    ],
)
def test_find_max_handles_boundary_positions(scores, expected):
    assert find_max(scores) == expected


def test_find_max_raises_index_error_for_empty_scores():
    with pytest.raises(IndexError):
        find_max([])