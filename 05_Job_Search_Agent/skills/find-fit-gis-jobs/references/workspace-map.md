# Workspace map

## Sources of truth

- `CLAUDE.md`: current identity, profile, constraints, claims, and application workflow.
- `00_Master_Files/`: master CVs, certificates, reference letters.
- `01_Tracker/companies_tracker.csv`: one row per application and current status.
- `02_Companies/YYYY-MM-DD_Company_Role_Track/`: job description, fit analysis, documents, and notes.
- `03_Reference/job_sources.md`: preferred sources and target employers.
- `05_Job_Search_Agent/config.json`: search tracks, queries, sources, and output directory.

Update this file if your own folder structure diverges from the default.

## Duplicate checks

Compare normalized employer name, role family, canonical URL, folder name, and
tracker status. A differently worded title at the same employer can still
conflict when it belongs to the same team or role family.

Statuses such as Sent, Awaiting Response, Interview, or another active process
require special caution. Rejected or withdrawn applications are history, but
repeated applications still need a clear reason and consistent facts.

## Report rules

Write search-only reports to `05_Job_Search_Agent/digests/`. A digest is not
an application record. Create a company folder and tracker row only after a
role is selected for the application workflow.
