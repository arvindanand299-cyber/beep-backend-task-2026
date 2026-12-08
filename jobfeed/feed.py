
"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai"
}


def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)


def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []

    for j in jobs:
        url = j["url"]
        parts = urlsplit(url)


        query = [
            (key, value)
            for key, value in parse_qsl(parts.query)
            if not key.lower().startswith("utm_")
        ]

        clean_url = urlunsplit((
            parts.scheme.lower(),
            parts.netloc.lower(),
            parts.path,
            urlencode(query),
            ""
        ))

        k = (
            j["company"].strip().lower(),
            j["title"].strip().lower(),
            j["city"].strip().lower(),
            clean_url
        )

        if k not in seen:
            seen.add(k)
            out.append(j)

    return out


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    results = fresher_feed(jobs) if fresher_only else [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
    ]

    if city:
        target_city = normalize_city(city).lower()
        results = [
            job for job in results
            if job["city"].lower() == target_city
        ]

    if role_contains:
        keyword = role_contains.strip().lower()
        results = [
            job for job in results
            if keyword in job["title"].lower()
        ]

    return sorted(
        results,
        key=lambda job: job.get("posted_on", ""),
        reverse=True
    )