import pytest

from load_scores import load_scores


def write_csv(tmp_path, contents):
    path = tmp_path / "scores.csv"
    path.write_text(contents, encoding="utf-8")
    return path


def test_loads_valid_rows_strips_whitespace_and_keeps_duplicate_names(tmp_path):
    path = write_csv(
        tmp_path,
        "name,score\n"
        " 김하나 , 0 \n"
        '"최,네번",100\n'
        "김하나,88\n",
    )

    kept, skipped = load_scores(path)

    assert kept == [("김하나", 0), ("최,네번", 100), ("김하나", 88)]
    assert skipped == []


def test_header_only_file_returns_empty_results(tmp_path):
    path = write_csv(tmp_path, "name,score\n")

    assert load_scores(path) == ([], [])


def test_utf8_bom_is_accepted(tmp_path):
    path = write_csv(tmp_path, "\ufeffname,score\n홍길동,75\n")

    assert load_scores(path) == ([("홍길동", 75)], [])


def test_missing_file_raises_file_not_found_error(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "missing.csv")


@pytest.mark.parametrize(
    ("row", "reason"),
    [
        ("한사람", "열 개수가 2가 아님"),
        ("한사람,90,비고", "열 개수가 2가 아님"),
        (" ,90", "이름이 비어 있음"),
        ("한사람,", "점수가 비어 있음"),
        ("한사람,결석", "점수가 정수가 아님"),
        ("한사람,90.5", "점수가 정수가 아님"),
        ("한사람,-1", "점수가 0~100 밖"),
        ("한사람,101", "점수가 0~100 밖"),
    ],
)
def test_invalid_rows_are_recorded(tmp_path, row, reason):
    path = write_csv(tmp_path, f"name,score\n{row}\n")

    kept, skipped = load_scores(path)

    assert kept == []
    assert skipped == [(2, row, reason)]


def test_blank_lines_are_ignored_and_later_line_numbers_are_preserved(tmp_path):
    path = write_csv(tmp_path, "name,score\n\n홍길동,80\n\n한사람,101\n")

    kept, skipped = load_scores(path)

    assert kept == [("홍길동", 80)]
    assert skipped == [(5, "한사람,101", "점수가 0~100 밖")]
