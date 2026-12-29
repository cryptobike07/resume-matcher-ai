
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


CITIES = [
    "Manila",
    "Quezon City",
    "Makati",
    "Cebu City",
    "Davao City",
    "Pasig",
    "Taguig",
    "Baguio",
    "Iloilo City",
    "Cagayan de Oro",
]

SKILLS = [
    "Python",
    "python ",
    "Java",
    "JavaScript",
    "Node.js",
    "NodeJS",
    "SQL",
    "PostgreSQL",
    "Machine Learning",
    "Data Analysis",
    "React",
    "Docker",
    "AWS",
    "Git",
    "FastAPI",
    "Excel",
    "Power BI",
    "TensorFlow",
    "Communication",
    "Project Management",
]

JOB_TITLES = [
    "Python Developer",
    "Data Analyst",
    "Machine Learning Engineer",
    "Backend Developer",
    "Frontend Developer",
    "Software Engineer",
    "AI Engineer",
    "Data Scientist",
    "Business Intelligence Analyst",
    "Full Stack Developer",
]

START_DATE = datetime(2025, 1, 1, tzinfo=timezone.utc)
END_DATE = datetime(2025, 6, 30, 23, 59, 59, tzinfo=timezone.utc)


def random_timestamp(rng: random.Random) -> str:
    """Generate a deterministic UTC timestamp within six months."""
    total_seconds = int((END_DATE - START_DATE).total_seconds())
    timestamp = START_DATE + timedelta(
        seconds=rng.randint(0, total_seconds)
    )
    return timestamp.isoformat().replace("+00:00", "Z")


def generate_dataset(seed: int = 42) -> dict[str, list[dict[str, Any]]]:
    """Generate reproducible synthetic candidates, jobs and outcomes."""

    rng = random.Random(seed)

    candidates = []

    for candidate_number in range(1, 301):
        years_exp = rng.choices(
            population=[0, 1, 2, 3, 5, 7, 10],
            weights=[20, 15, 15, 15, 15, 12, 8],
            k=1,
        )[0]

        skill_count = rng.randint(0, 8)
        raw_skills = rng.sample(SKILLS, k=skill_count)

        resume_text = (
            f"Candidate {candidate_number} has {years_exp} "
            f"years of professional experience. "
            f"Skills include: {', '.join(raw_skills)}."
        )

        candidates.append({
            "candidate_id": f"CAND-{candidate_number:04d}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": resume_text,
        })

    jobs = []

    for job_number in range(1, 61):
        required_count = rng.randint(2, 5)
        required_skills = rng.sample(SKILLS, k=required_count)

        remaining_skills = [
            skill for skill in SKILLS
            if skill not in required_skills
        ]

        preferred_count = rng.randint(1, 3)
        preferred_skills = rng.sample(
            remaining_skills,
            k=preferred_count,
        )

        jobs.append({
            "job_id": f"JOB-{job_number:04d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": random_timestamp(rng),
        })

    # Sample 1,200 unique candidate-job pairs.
    candidate_job_pairs = rng.sample(
        [
            (candidate["candidate_id"], job["job_id"])
            for candidate in candidates
            for job in jobs
        ],
        k=1200,
    )

    applications = []

    for application_number, (candidate_id, job_id) in enumerate(
        candidate_job_pairs,
        start=1,
    ):
        applications.append({
            "application_id": f"APP-{application_number:05d}",
            "candidate_id": candidate_id,
            "job_id": job_id,
            "applied_at": random_timestamp(rng),
            "shortlisted": rng.choices(
                population=[0, 1],
                weights=[75, 25],
                k=1,
            )[0],
        })

    return {
        "candidates": candidates,
        "jobs": jobs,
        "applications": applications,
    }


def write_dataset(
    dataset: dict[str, list[dict[str, Any]]],
    output_dir: str = "data/synthetic",
) -> None:
    """Write datasets as stable, reproducible JSONL files."""

    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)

    for dataset_name, records in dataset.items():
        output_file = destination / f"{dataset_name}.jsonl"

        with output_file.open("w", encoding="utf-8", newline="\n") as file:
            for record in records:
                file.write(
                    json.dumps(
                        record,
                        ensure_ascii=False,
                        separators=(",", ":"),
                    )
                    + "\n"
                )


if __name__ == "__main__":
    generated_data = generate_dataset(seed=42)
    write_dataset(generated_data)

    print("Synthetic dataset generated successfully.")

    for name, records in generated_data.items():
        print(f"{name}: {len(records)} records")

