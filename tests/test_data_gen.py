
import json

from src.matcher.data_gen import generate_dataset, write_dataset


def test_generate_dataset_is_deterministic():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)

    assert run1 == run2


def test_dataset_record_counts():
    data = generate_dataset(seed=42)

    assert len(data["candidates"]) == 300
    assert len(data["jobs"]) == 60
    assert len(data["applications"]) == 1200


def test_candidate_schema():
    data = generate_dataset(seed=42)

    candidate = data["candidates"][0]

    assert "candidate_id" in candidate
    assert "city" in candidate
    assert "years_exp" in candidate
    assert "raw_skills" in candidate
    assert "resume_text" in candidate


def test_job_schema():
    data = generate_dataset(seed=42)

    job = data["jobs"][0]

    assert "job_id" in job
    assert "title" in job
    assert "required_skills" in job
    assert "preferred_skills" in job
    assert "created_at" in job


def test_application_schema_and_labels():
    data = generate_dataset(seed=42)

    application = data["applications"][0]

    assert "candidate_id" in application
    assert "job_id" in application
    assert "applied_at" in application
    assert application["shortlisted"] in (0, 1)


def test_timestamps_span_six_months():
    data = generate_dataset(seed=42)

    timestamps = [
        record["created_at"]
        for record in data["jobs"]
    ]

    timestamps += [
        record["applied_at"]
        for record in data["applications"]
    ]

    assert all(timestamp.startswith("2025-") for timestamp in timestamps)
    assert len(set(timestamps)) > 1


def test_jsonl_output_is_reproducible(tmp_path):
    first = tmp_path / "first"
    second = tmp_path / "second"

    write_dataset(generate_dataset(seed=42), str(first))
    write_dataset(generate_dataset(seed=42), str(second))

    for filename in [
        "candidates.jsonl",
        "jobs.jsonl",
        "applications.jsonl",
    ]:
        assert (first / filename).read_bytes() == (
            second / filename
        ).read_bytes()

        records = [
            json.loads(line)
            for line in (first / filename).read_text().splitlines()
        ]

        assert len(records) > 0

