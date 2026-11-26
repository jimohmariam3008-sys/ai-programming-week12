import pytest

from load_scores import load_scores


def _write_csv(tmp_path, contents):
    path = tmp_path / "scores.csv"
    path.write_bytes(contents.encode("utf-8"))
    return path


def test_loads_valid_scores_and_keeps_duplicate_names(tmp_path):
    path = _write_csv(
        tmp_path,
        'name,score\nsame,0\nsame,100\n"Comma, Name",42\n',
    )

    kept, skipped = load_scores(path)

    assert kept == [("same", 0), ("same", 100), ("Comma, Name", 42)]
    assert skipped == []


def test_skips_invalid_rows_and_preserves_line_numbers_and_original_lines(tmp_path):
    contents = (
        "name,score\n"
        ",90\n"
        "only-one-column\n"
        "too,many,columns\n"
        "empty-score,\n"
        "not-an-integer,abc\n"
        "below-range,-1\n"
        "above-range,101\n"
        "\n"
        "valid-zero,0\n"
        "valid-hundred,100\n"
    )
    path = _write_csv(tmp_path, contents)
    original_contents = path.read_bytes()

    kept, skipped = load_scores(path)

    assert kept == [("valid-zero", 0), ("valid-hundred", 100)]
    assert [(line_number, original_line) for line_number, original_line, _ in skipped] == [
        (2, ",90"),
        (3, "only-one-column"),
        (4, "too,many,columns"),
        (5, "empty-score,"),
        (6, "not-an-integer,abc"),
        (7, "below-range,-1"),
        (8, "above-range,101"),
    ]
    assert all(reason for _, _, reason in skipped)
    assert path.read_bytes() == original_contents


def test_header_only_file_returns_empty_results(tmp_path):
    path = _write_csv(tmp_path, "name,score\n")

    assert load_scores(path) == ([], [])


def test_missing_file_raises_file_not_found_error(tmp_path):
    missing_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        load_scores(missing_path)