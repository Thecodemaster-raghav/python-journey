# for testing the output
from pipeline import find_index, join_clips, search_or, search_and, search, build_index_rows, convert_secs, find_silences, count_words, longest_line, rows, find_texts, convert_to_buckets
import pytest

def test_convert_secs():
    assert convert_secs("00:00:01,000") == pytest.approx(1.00)
    assert convert_secs("00:00:03,160") == pytest.approx(3.16)
    assert convert_secs("00:00:05,000") == pytest.approx(5.00)
    assert convert_secs("00:00:05,500") == pytest.approx(5.50)
    assert convert_secs("00:00:07,980") == pytest.approx(7.98)
    assert convert_secs("00:00:20,957") == pytest.approx(20.957)

def test_find_silences():
    assert find_silences([{"start": 3.16, "end": 5.00}, {"start":5.50, "end":7.90}], 0.3) == [(5.00, 5.50)]

def test_count_words():
    assert count_words([{"text":"hey karan, how was your day?"}]) == 6

def test_longest_line():
    assert longest_line(rows)["start"] == 7.98
    assert longest_line(rows[::-1])["start"] == 7.98

def test_find_word():
    result = find_texts(rows, "how")
    assert len(result) == 3
    assert result[0]["start"] == 1.0
    assert result[1]["start"] == 3.16
    assert result[2]["start"] == 5.5

def test_convert_to_buckets():
    result = convert_to_buckets(rows)
    assert len(result) == 20
    assert len(result[("ep1", 5)]) == 1
    assert len(result[("ep1", 3)]) == 2
    assert len(result[("ep1", 7)]) == 2

def test_build_rows():
    index = build_index_rows(rows)
    assert index["how"] == [('ep1', 1.0), ('ep1', 3.16), ('ep1', 5.5)]

def test_search_index():
    index = build_index_rows(rows)
    assert search(index, "hey") == [('ep1', 1.0), ('ep1', 5.5)]

def test_search_and():
    index = build_index_rows(rows)
    assert search_and(index, "how", "hey") == [('ep1', 7.98)]
    assert search_and(index, "are", "you") == [('ep1', 7.98)]

def test_search_or():
    index = build_index_rows(rows)
    assert search_or(index, "how", "are") == [('ep1', 7.98)]
    assert search_or(index, "pizza", "you") == [('ep1', 5.5), ('ep1', 7.98)]

def test_join_clips():
    buckets      = convert_to_buckets(rows)      # (video, second) → texts
    bucket_index = find_index(buckets)           # word → [(video, second), ...]
    seconds = search(bucket_index, "hey")
    assert join_clips(seconds) == [('ep1', 1, 3), ('ep1', 5, 7)]
    seconds = search(bucket_index, "none")
    assert join_clips(seconds) == []