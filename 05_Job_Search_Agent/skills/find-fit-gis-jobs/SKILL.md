---
name: find-fit-gis-jobs
description: GIS/geospatial example skill. Search for current GIS, geospatial, mobility, accessibility, transport-planning, and GeoIT jobs; inspect each full posting; compare it with your latest CV, skills, constraints, and application history; remove duplicates and misleading keyword matches; rank genuine fits; and save a dated shortlist. Rewrite references/candidate-fit.md and config.json with your own sub-specialty before using this for real.
---

# Find Fit GIS Jobs (worked example — rewrite for your specialty)

This skill is shipped as a working example for the GIS/geospatial field. The
search-and-score *mechanism* (gate obvious mismatches, score viable roles,
dedupe against your tracker, save a dated digest) applies to any specialty
within GIS. What needs to change per person is **the specific evidence and
gaps in `references/candidate-fit.md`** — everyone in this field has a
different sub-specialty (e.g. cartography vs. spatial data engineering vs.
transport modeling vs. WebGIS administration), so a shared fit profile would
misrepresent someone's actual strengths.

Before using this skill for real: open `references/candidate-fit.md` and
replace every line with your own evidence, gaps, and false-positive patterns.
Also update `config.json` with your own target keywords, locations, and tracks.

## Purpose

Create a quality-controlled shortlist, not a dump of search results. Verify
the full job description, compare it with the current workspace evidence, and
explain each decision honestly.

## Load the current evidence first

Work from the `Career Growth` workspace root.

1. Read `CLAUDE.md` completely. It is the current source of truth for
   identity, availability, permit, language, and claims.
2. Read the latest relevant CV in `00_Master_Files/`.
3. Run `python3 05_Job_Search_Agent/skills/find-fit-gis-jobs/scripts/summarize_tracker.py 01_Tracker/companies_tracker.csv`.
4. Read `references/candidate-fit.md` and `references/workspace-map.md`.
5. For a possible duplicate or strategically important employer, inspect its
   folder under `02_Companies/`, especially `00_job_description.md`,
   `01_analysis.md`, and `notes.md`.

If a static reference conflicts with `CLAUDE.md`, the latest CV, or a dated
application note, use the newer primary evidence and mention the change.

## Search workflow

1. Search recent public listings on job boards relevant to your market and
   sub-specialty (configure in `config.json`). If a signed-in browser session
   is available, use it only within your own authorization.
2. Use search terms in every language relevant to your target markets, mixing
   your specialty's tool names with role-title variants.
3. Prefer listings posted in the last 24 hours or 7 days. Record the posting
   date or say when it is unavailable.
4. Open every full posting before scoring it. Never judge from the title or
   snippet alone.
5. Capture: title, employer, location, remote/hybrid status, contract,
   salary, deadline, responsibilities, required versus desirable skills,
   language requirements, driving/fieldwork requirements, and canonical
   application link.
6. Check the tracker and company folders for the same role, URL, employer, or
   closely related live application.

## Gate obvious mismatches

Mark **Skip** when a hard condition is unmet:

- wrong specialization despite a GIS/geo keyword;
- seniority or people-management experience is mandatory and you don't have it;
- a language level you don't hold is mandatory;
- a licence, certification, or fieldwork requirement is mandatory now and you
  don't have it;
- a core mandatory tool/platform is one you don't actually have hands-on
  experience with (list your own gaps in `candidate-fit.md`);
- restricted eligibility, unsuitable contract type, materially unsuitable
  hours, or a clear conflict-of-interest employer (see `CLAUDE.md` Section 9);
- an active or duplicate application would create contradictory or
  scattergun applications.

Do not reject a role merely because a learnable tool is listed as desirable.

## Score viable roles

Score each dimension from 0 to 5:

- Core work alignment: your specialty's core tools and day-to-day work.
- Domain alignment: the sub-field(s) you actually want more of.
- Evidence strength: how directly your CV/projects prove the requested work.
- Practical fit: language, seniority, location/work mode, start date,
  contract, salary, licence.
- Career value: growth trajectory and credible employment/permit value.

Use the weighted score:

`30% core + 20% domain + 20% evidence + 20% practical + 10% career value`

Decisions:

- **Apply now:** at least 75/100, no hard blocker.
- **Consider:** 60-74/100 or one important ambiguity that must be checked.
- **Skip:** below 60/100, a hard blocker, or a duplicate/conflicting application.

The score supports judgment; it does not override a hard blocker.

## Deliver and save

Lead with up to 10 best roles, sorted by decision and score. For each include:

- score and decision;
- role, employer, location/work mode;
- direct link;
- 2-3 concrete fit reasons;
- honest gaps and whether they are required or desirable;
- duplicate/application-history note;
- recommended next action.

Add a short skip appendix only when it prevents you from reconsidering
misleading results. Save the report as:

`05_Job_Search_Agent/digests/YYYY-MM-DD_job_shortlist.md`

Do not create company folders, change tracker status, submit applications, or
send messages during the search stage. After you select a role, re-open the
live posting and handle the application under the workspace application
workflow.

## Accuracy rules

- Use evidence-only claims. Never invent experience, contacts, degrees,
  language levels, licences, or work authorization.
- Never invent a specialization label the job description doesn't ask for.
- Distinguish required qualifications from "desirable", "ideally", or "a plus".
- Do not expose login credentials or sensitive browser data in reports.
- Verify salary, permit thresholds, deadlines, and other time-sensitive facts
  from a current authoritative source before relying on them.
