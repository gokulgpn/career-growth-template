# Setup guide

This is a template for running your job search through Claude Code: one folder
that holds your CV masters, a per-company application record, a tracker, and a
`CLAUDE.md` that tells Claude how to run the whole intake-to-PDF workflow without
you re-explaining it every time.

Everyone using this template starts from the same empty structure and fills in
their own facts. Nothing here is pre-filled with anyone's personal data.

## 1. Copy this folder

Duplicate `Career-Growth-Template/` somewhere Claude Code can read and write to
(local disk or a cloud-synced folder like OneDrive/Dropbox). Rename it to
whatever you like, e.g. `Career Growth`.

## 2. Fill in `CLAUDE.md` Section 0

Open `CLAUDE.md` and fill in Section 0 ("WHO I AM") with your own name, contact
details, education, work authorization status, languages, tech stack, and — most
importantly — your key differentiator: the specific, checkable thing that makes
your applications stand out (a tool you built, a project with real numbers, a
public dataset or repo).

Also fill in:
- Section 3's checkpoint preference (stop-and-approve vs. straight-through)
- Section 5's language/market rules for the markets you're targeting
- Section 9 if you have any employer conflicts to flag

## 3. Add your master documents

Drop your master CV(s) and cover letter template(s) into `00_Master_Files/`, and
any certificates you want the AI to be able to reference into
`00_Master_Files/Certificates/`.

## 4. Start the tracker

`01_Tracker/companies_tracker.csv` ships with header row only. Rows get added
automatically as you feed in job descriptions, per Section 4 of `CLAUDE.md`.

## 5. (Optional) Job-search scouting skill

`05_Job_Search_Agent/` contains an example Claude Code skill,
`find-fit-gis-jobs`, that searches job boards and scores listings against your
profile. It's written for GIS/geospatial roles as a worked example — the scoring
logic, gate rules, and report format are reusable for any field, but you'll want
to rewrite:

- `skills/find-fit-gis-jobs/references/candidate-fit.md` — replace the GIS-specific
  evidence, gaps, and false-positive list with your own field's equivalents.
- `skills/find-fit-gis-jobs/references/workspace-map.md` — update if your folder
  structure differs from the default.
- `config.json` — swap the keywords, locations, and tracks for your target roles
  and markets.
- Rename the skill folder/description if you want it to read as generic rather
  than GIS-specific.

If you don't want automated job scouting, just delete `05_Job_Search_Agent/`.

## 6. First run

Open Claude Code in the folder and paste in a real job description. Say
something like "new job came in, [paste]" — that's the trigger for the intake
procedure in Section 2 of `CLAUDE.md`.

## Tips

- **Getting a better-fitting CV or cover letter draft:** if you've already been
  discussing the role, the company, or your angle with another LLM (ChatGPT,
  Gemini, etc.) before bringing it here, export or copy that full conversation
  and paste it to Claude along with the job description. Claude drafts from
  whatever context it's given, so handing over the earlier discussion (not just
  a summary of it) means the draft reflects the actual nuance you already
  worked out, not a generic first pass.
- **Iterating on a draft that's close but not quite right:** don't just say "make
  it better." Paste back the specific feedback (yours, a mentor's, or another
  LLM's) or the relevant chat excerpt, and ask Claude to revise against that.
  Concrete input produces a concrete edit; vague instructions produce a vague
  rewrite.

## Notes

- This template assumes Claude Code (or another agent with file read/write and,
  ideally, web search) running with this folder as its working directory.
- The writing-style rules in Section 6a of `CLAUDE.md` (no em dashes, no AI-sounding
  phrasing) are opinionated but battle-tested — keep them unless you have a reason
  not to.
- Treat `CLAUDE.md` as a living document: update it whenever a fact about you
  changes (new certificate, permit status, project), the same way you'd update a
  CV.
