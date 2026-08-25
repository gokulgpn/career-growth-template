# Job Search Agent

This folder is a reserved space for an optional local job-scout skill. It
searches public job listings, scores them against your profile, and writes a
dated digest for review. It never submits applications or sends messages
automatically.

Default behavior:

- search public job listings using configured keywords and locations;
- score listings against the profile in `CLAUDE.md`;
- remove duplicates and compare against `01_Tracker/companies_tracker.csv`;
- write a dated digest for review;
- require approval before creating company folders or changing tracker status.

LinkedIn and Indeed accounts are not accessed automatically. Public listings
can be searched, but login, private recommendations, messages, and
application submission require manual review.

Before your first run, update `config.json` with your own target keywords,
locations, and tracks, and rewrite
`skills/find-fit-gis-jobs/references/candidate-fit.md` with your own evidence
and gaps — see that skill's `SKILL.md` for details. If you don't want
automated job scouting, delete this whole folder; it's optional.
