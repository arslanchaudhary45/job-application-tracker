"""Unit tests for jobs core logic."""
import pytest

import jobs as core


@pytest.fixture
def empty_store(tmp_path, monkeypatch):
    monkeypatch.setattr(core, "DATA_FILE", str(tmp_path / "applications.json"))
    return tmp_path


def _sample(**overrides):
    data = {'company': 'Acme Corp', 'role': 'Python Developer', 'location': 'Karachi', 'status': 'applied', 'applied_date': '2026-11-27'}
    data.update(overrides)
    return data


def test_add_and_list(empty_store):
    record = core.add_record(_sample())
    assert record["id"] == 1
    records = core.list_records()
    assert len(records) == 1
    assert records[0]["id"] == record["id"]


def test_add_requires_required_fields(empty_store):
    with pytest.raises(core.JobError):
        core.add_record(_sample(company=""))


def test_search_finds_matching_text(empty_store):
    core.add_record(_sample())
    needle = str(_sample()["company"])[:4]
    assert len(core.list_records(search=needle)) == 1
    assert core.list_records(search="zzzz-no-match") == []


def test_update_and_delete(empty_store):
    record = core.add_record(_sample())
    updated = core.update_record(record["id"], {"status": "interview"})
    assert updated["id"] == record["id"]
    assert core.delete_record(record["id"])["id"] == record["id"]
    assert core.list_records() == []
    with pytest.raises(core.JobError):
        core.get_record(record["id"])


def test_stats_counts(empty_store):
    core.add_record(_sample())
    core.add_record(_sample())
    assert core.stats()["total"] == 2


def test_update_missing_record_raises(empty_store):
    with pytest.raises(core.JobError):
        core.update_record(999, {"status": "interview"})



def test_upcoming_interviews(empty_store):
    core.add_record(_sample(status="interview",
                            interview_date="2999-01-15"))
    core.add_record(_sample(company="Old Corp", status="interview",
                            interview_date="2020-01-15"))
    upcoming = core.upcoming_interviews()
    assert len(upcoming) == 1
    assert upcoming[0]["company"] == "Acme Corp"

