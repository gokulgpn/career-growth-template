# CAREER GROWTH — Claude Code Master Instructions (TEMPLATE)

This file lives at the root of your "Career Growth" folder. Read it fully before
handling any job application task in this workspace.

**This is a template.** Everything in `[SQUARE BRACKETS]` is a placeholder — fill it
in with your own details before using this workflow for real. Nothing in this file
or folder is pre-filled with anyone's personal data; that's the point of a shared
template. See `SETUP.md` in this same folder for a step-by-step fill-in guide.

---

## 0. WHO I AM (always-on context)

Fill this section in with your own facts. Everything here gets pulled into every
CV, cover letter, and outreach message this workflow produces, so keep it accurate
and update it whenever something changes (new certificate, permit status change,
new project). Suggested fields — adapt to your situation:

- **Name:**
- **Email (all CVs/outreach):**
- **Phone:**
- **Address:**
- **LinkedIn:**
- **Portfolio (if you have one):**
- **Current role / job title to use on CVs:**
- **Education:** degree(s), institution(s), status (completed / in progress / thesis
  submitted awaiting certificate — be precise about what's actually true today,
  don't round up to "completed" before the paperwork exists).
- **Work authorization / residence permit status** (if applicable): exact permit
  type and expiry. Never leave this vague or invent a status you don't have.
- **Language levels** (with certificate level, e.g. "German B1.2, working toward B2").
- **Key differentiator(s):** the 1-3 things that make your applications stand out
  from a generic candidate in your field — a tool you built, a dataset you
  publicly shipped, a measurable result. Something checkable, not a soft-skill claim.
- **Tech stack / tools:** be specific about what you've actually used hands-on vs.
  what you've only read about. Note known gaps explicitly so you (and the AI) never
  overclaim a tool you don't have real experience with.
- **Certificates on file:** list them with exact titles as they appear on the
  certificate, and where the PDFs live in `00_Master_Files/Certificates/`.
- **Salary target / market band** (if you want the workflow to reference it).
- **Employment history detail:** anything a reference letter states precisely
  (start date, employer address, manager name) — mirror that phrasing rather than
  re-describing it loosely.
- **Named projects you can cite verbatim:** exact project titles, consortium
  partners, client — get names right, they're checkable.

---

## 1. FOLDER STRUCTURE

```
Career Growth/
├── CLAUDE.md                          ← this file
├── SETUP.md                           ← fill-in guide for this template
├── 00_Master_Files/
│   ├── CV_Master_DE.docx (or your language variants)
│   ├── CV_Master_EN.docx
│   ├── CoverLetter_Template_*.docx
│   └── Certificates/
├── 01_Tracker/
│   └── companies_tracker.csv          ← single source of truth, one row per application
├── 02_Companies/
│   └── YYYY-MM-DD_CompanyName_RoleShort_Track/
│       ├── 00_job_description.md      ← raw JD as received
│       ├── 01_analysis.md             ← Step 1–3 output (keywords, CV plan, letter outline)
│       ├── 02_draft_preview.md        ← Step 4 draft (profile, skills, bullets, letter text)
│       ├── CV_YourName_CompanyName.docx / .pdf
│       ├── CoverLetter_YourName_CompanyName.docx / .pdf
│       ├── emails/
│       │   └── outreach_YYYY-MM-DD.md
│       └── notes.md                   ← contact names, interview notes, follow-up dates
├── 03_Reference/
│   ├── workflow_prompt.md             ← the Step 1–6 ATS workflow, kept verbatim for reuse
│   └── job_sources.md                 ← target company list + job sources, tiered by fit
└── 05_Job_Search_Agent/               ← optional: automated job-scouting skill (GIS example included)
```

**Folder naming convention:**
`YYYY-MM-DD_CompanyName_RoleShort_Track`
Track is whatever markets you're applying across — e.g. `DE` (Germany), `ME` (Middle
East/Gulf), `INT` (other international/remote). Adjust the track codes to your own
target markets.

---

## 2. NEW JOB INTAKE PROCEDURE

Whenever you paste a new job description, a LinkedIn post, or a recruiter's message,
this should happen automatically without you having to re-explain it:

1. **Identify** company name, role title, and track from the text. If ambiguous, ask once.
2. **Create** the company folder using the naming convention above.
3. **Save** the raw JD into `00_job_description.md`.
4. **Run the standing workflow** (Section 3 below) — assess fit and flag gaps honestly
   first, then go straight through to finished documents (or pause first, if you
   prefer a checkpoint — see the note in Section 3).
5. **Update** `companies_tracker.csv` with a new row (Section 4).
6. If a recruiter/HR contact is mentioned by name, log it in `notes.md` and offer to
   draft a short outreach email (see Section 6).

Treat a quick, typo-heavy "new job came in, [paste]" as a full trigger for this
procedure — interpret intent, don't stall on wording.

---

## 3. STANDING APPLICATION WORKFLOW

Decide up front whether you want an approval checkpoint between fit-analysis and
drafting, or a single uninterrupted pass straight to finished PDFs. Both are valid;
state your preference here so the AI doesn't have to guess:

> **Checkpoint preference:** [choose one — "no checkpoint, go straight through" or
> "stop after fit assessment and wait for a go-ahead"]

**Fit assessment (always required, checkpoint or not)**
- Extract key responsibilities, technical skills, tools/software, employer
  keywords, soft skills from the JD.
- Honestly flag real gaps: language level, missing tools, seniority mismatch,
  eligibility blockers, employment type, salary band vs. target, relocation.
- If the role is a clear mismatch (wrong field, hard eligibility block, a
  requirement you plainly don't meet), say so and stop rather than drafting
  documents for it. A soft gap ("nice to have", "ideally") is not a reason to stop;
  a stated hard requirement you don't meet is.

**Then, following your checkpoint preference:**
- CV adaptation (profile, skills, bullets — check whether your key differentiator
  belongs up front for this specific role)
- Cover letter, following the tone rules in Section 6a/6b
- Save both as **PDF** into the company folder (DOCX too if useful)
- All email, LinkedIn, and portfolio references as real clickable hyperlinks
- Update the tracker row and `notes.md`

**Only pause mid-task for:**
- Facts only you can supply that change document content (availability date,
  notice period, salary expectation, relocation confirmation)
- A genuine conflict or risk not already covered by a standing rule (see Section 9)
- The role turning out to be materially different from what was asked

**Report once, at the end:** finished files and where they are, what changed vs.
the master, anything you need to decide before sending, and anything cut and why.

---

## 4. TRACKER FIELDS (companies_tracker.csv)

One row per application/lead. Columns:

`Date Added | Company | Role | Location | Track | Source (LinkedIn/Email/Portal/Referral) | HR Contact | Contact Email | Status | Last Action Date | Next Step | Folder Link`

Status values: `Researching → Drafting → Sent → Awaiting Response → Interview → Rejected → Offer → Withdrawn`

Update this file every time an application moves stage — don't wait to be asked.

---

## 5. LANGUAGE & MARKET RULES

Adjust to your own target markets and language pairs. Example (Germany + English-
speaking international):

- **Germany-based roles:** German CV + Anschreiben, based on your German master template.
- **English-speaking / international roles:** English CV + Cover Letter, based on
  your English master template.
- **Portfolio link to use:** match the document language if you maintain
  language-specific portfolio pages.

---

## 6. OUTREACH & TONE RULES

- Short, punchy, human-toned messages — not corporate boilerplate.
- Lead with your standout skill/differentiator, not caveats.
- Email is the primary channel. LinkedIn outreach to individual contacts is a
  **follow-up only**, used if there's no response after 1-2 weeks.
- Where a formal requirement isn't met, acknowledge it honestly in the letter
  rather than dodging it.
- Write in your own voice — brief, informal messages are fine as source input;
  the AI should interpret intent, not nitpick wording, and apply any correction
  you give immediately without needing it repeated.

---

## 6a. WRITING STYLE — HARD RULES FOR ANYTHING THAT GOES OUT

**NO LONG DASHES.** Never use em dashes (—) or en dashes (–) in CVs, cover letters,
emails, or any text sent to an employer. Use a comma, a colon, a full stop, or
restructure the sentence. Applies in every language you write in. Exception: date
and number ranges in a CV (`01/2024 – present`, `46-75%`) are fine.

Other style rules for outgoing text:
- Short sentences. No stacked subordinate clauses.
- Say things the way a person actually says them, not the way a document says them.
- No filler closers ("Please don't hesitate to reach out", "Ich stehe jederzeit
  gerne zur Verfügung").
- Never explain your own reasoning inside the message. Rationale belongs in the
  analysis notes, not in the email to the recruiter.
- Match the recipient's register: if they write casually, reply casually.

**What makes a draft read as AI-written (check every draft against this list):**
- Announcing what a paragraph is about before saying it ("A quick update, since
  something has changed since my first email:") — just say the thing.
- Quoting certificate/level language in casual mail. Levels belong in formal
  applications only, not chat-style follow-ups.
- Long compound nouns or jargon where a short phrase works.
- Exact dates in casual messages ("on July 27th") where "last week" reads more human.
- Listing every tool you know. Name two, not five. Drop what the reader assumes.
- Every sentence a complete, symmetrical clause. Real messages use fragments.
- Evenly-weighted paragraphs. Humans write one long and three short.

Rule of thumb: if a sentence would sound odd said aloud to the person, cut or
shorten it. Shorter is almost always more human. Halve the draft before sending.

## 6b. PROJECT NAMES — USE THE EXACT TITLE

Get project names right; they're checkable and a wrong name looks careless. If
unsure of a project's exact title, check the source report before writing it into
an application.

---

## 7. DOCUMENT DELIVERY STANDARDS

- Always deliver final CV/cover letter as **PDF**. Provide DOCX too if useful for
  further editing.
- All contact/portfolio references must be live hyperlinks, not plain text.
- Keep formatting clean and ATS-friendly — avoid tables/graphics that break
  parsing for ATS systems.

---

## 8. THINGS TO REMEMBER ACROSS SESSIONS

- State where this folder actually lives (local path / cloud-synced path) so the
  AI treats reads/writes as happening directly in this folder structure, not a
  scratch space.
- New job descriptions will keep arriving over time — this file plus the tracker
  is the persistent memory across all of them. Always check
  `01_Tracker/companies_tracker.csv` and existing `02_Companies/` folders before
  treating a company as new, to avoid duplicate outreach.
- If you apply across multiple markets (e.g. domestic + Gulf/international), say
  so explicitly — don't let the AI default every application to one language.

---

## 9. EMPLOYERS TO AVOID (conflict of interest)

If you're currently employed somewhere with client or commercial relationships,
list any employer the AI should never suggest applying to while you're still
there, and why. Applying to your own employer's client can look like going around
them and put the relationship at risk. Example structure:

- **[Employer/Client name]** — [why it's a conflict]. **Decided [date]: not
  applying.** Do not raise again while employed at [your current employer].

If a promising employer turns out to have this kind of conflict, flag it before
drafting anything, and ask rather than assume.
