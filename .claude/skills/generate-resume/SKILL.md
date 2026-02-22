---
name: generate-resume
description: Generate a tailored resume for a job posting. Use when user runs /generate-resume with a job description (URL or pasted text). Orchestrates job-parser, matcher, writer, and reviewer agents with interactive checkpoints.
---

# Generate Resume

Orchestrate the resume generation pipeline with user checkpoints.

## Input
- Job description: URL (fetched via WebFetch) or pasted text
- Optional: Target company name

## Workflow

### Step 1: Parse Job Description
Delegate to `job-parser` agent with the job description.
**Checkpoint**: Show extracted requirements, ask user to confirm or edit.

### Step 2: Match Profile
Delegate to `resume-matcher` agent with confirmed requirements.
**Checkpoint**: Show selected items, ask user to include/exclude any.
- Track any **approved gaps** (skills/keywords user confirms they don't have)
- These will be passed to reviewer to ignore in quality scoring

### Step 3: Write Resume
Delegate to `resume-writer` agent with:
- **Job requirements and ATS keywords** (from Step 1)
- **List of selected items BY FILENAME ONLY** - e.g., "include experiences: redhat.md, offisito.md"
- **Skills to highlight** (list of skill names)
- **DO NOT pass profile content** - agent must read files directly
- **DO NOT pass education details** - agent must read from profiles/education/*.md

### Step 4: Review Quality (Auto-Feedback Loop)
Delegate to `resume-reviewer` agent with:
- The generated resume HTML
- Job requirements
- **Approved gaps list** (keywords user already acknowledged missing)

**Auto-feedback loop**:
1. Reviewer analyzes and returns quality score + actionable fixes
2. If score < 85 AND there are auto-fixable issues:
   - Pass feedback to `resume-writer` to revise
   - Re-run reviewer on updated resume
   - Repeat until score >= 85 or max 3 iterations
3. Auto-fixable issues include:
   - Missing keywords that CAN be added (user has the skill)
   - Weak bullets needing stronger action verbs
   - Summary not targeting role keywords
4. NOT auto-fixable (require user input):
   - Missing metrics (need user to provide numbers)
   - Approved gaps (user confirmed they lack this skill)
   - Content cuts for page length

**Checkpoint**: Show final quality report after loop completes.

### Step 5: Generate PDF
If approved, run:
```bash
python .claude/skills/generate-resume/scripts/html_to_pdf.py "output/YYYY-MM-DD_<Company>/<FirstName>_<LastName>_<Position>_Resume.html" "output/YYYY-MM-DD_<Company>/<FirstName>_<LastName>_<Position>_Resume.pdf"
```

If >1 page error, apply **auto-trimming** directly on the HTML (no user checkpoint needed):
1. Shorten verbose bullets — remove filler words, redundant phrases, trailing clauses
2. Drop the weakest bullet from entries with 3 bullets (e.g., team composition, context-only bullets)
3. Condense summary wording
4. Re-run PDF generation after each trim pass (max 3 attempts)

**Only checkpoint with user** if auto-trimming is insufficient and entire entries/sections need removal.

### Step 6: Merge with Gradesheet (On Request Only)
Only when the user explicitly asks to merge/attach a gradesheet, run:
```bash
python .claude/skills/generate-resume/scripts/merge_pdfs.py "output/YYYY-MM-DD_<Company>/<Resume>.pdf" "profiles/Grade-Sheet.pdf" "output/YYYY-MM-DD_<Company>/<Resume>.pdf"
```
This overwrites the resume PDF with the merged version (resume + gradesheet appended).

### Step 7: Complete
Report final paths:
- Folder: `output/YYYY-MM-DD_<Company>/`
- HTML: `output/YYYY-MM-DD_<Company>/<FirstName>_<LastName>_<Position>_Resume.html`
- PDF: `output/YYYY-MM-DD_<Company>/<FirstName>_<LastName>_<Position>_Resume.pdf`

## Approved Gaps Tracking
Throughout the workflow, maintain a list of **approved gaps**:
- Keywords the user confirmed they don't have experience with
- Skills marked as "skip" during matching checkpoint
- These are excluded from keyword coverage scoring by reviewer

Example: If user says "skip NPU and SLAM", add `["NPU", "SLAM"]` to approved gaps.

## Checkpoint Pattern
At each checkpoint:
1. Present agent output clearly
2. Ask: "Continue to next step, or would you like to make changes?"
3. If changes requested, accept feedback and re-run that agent

## CRITICAL: Data Passing Rules

**NEVER pass profile content data to agents.** Agents read files directly.

When delegating to agents, pass ONLY:
- **Job requirements**: keywords, responsibilities, required skills
- **File references**: filenames to include (e.g., "include: redhat.md, offisito.md")
- **User decisions**: approved gaps, skills to highlight, emphasis preferences

**NEVER pass** to agents:
- Education details (dates, degrees, institutions)
- Experience descriptions or bullet points
- Contact information
- Project descriptions
- Any content that exists in profile files

**Why?** Agents must read `profiles/` files directly to ensure accuracy. Passing content in prompts risks data corruption and hallucination.
