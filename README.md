# Resume Generator

AI-powered resume tailoring using Claude Code agents. Generates ATS-optimized, single-page PDFs tailored to specific job postings.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER INTERACTION                         │
│  1. Store your profile (experience, projects, skills)           │
│  2. Run /generate-resume with a job description or URL          │
│  3. Review and approve at each step                             │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     /generate-resume SKILL                      │
│  Coordinates the pipeline and manages user checkpoints          │
└─────────────────────────────────────────────────────────────────┘
         │              │              │              │
         ▼              ▼              ▼              ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│  JOB PARSER  │ │   MATCHER    │ │   WRITER     │ │   REVIEWER   │
│    AGENT     │ │    AGENT     │ │    AGENT     │ │    AGENT     │
├──────────────┤ ├──────────────┤ ├──────────────┤ ├──────────────┤
│ • Extract    │ │ • Score      │ │ • Generate   │ │ • ATS score  │
│   job title  │ │   experience │ │   summary    │ │ • Keyword    │
│ • Identify   │ │ • Score      │ │ • Rewrite    │ │   coverage   │
│   must-haves │ │   projects   │ │   bullets    │ │ • Auto-fix   │
│ • Extract    │ │ • Score      │ │ • Fit to     │ │   loop (3x)  │
│   keywords   │ │   certs      │ │   1 page     │ │ • Escalate   │
└──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                       PDF GENERATOR                             │
│  WeasyPrint: HTML → ATS-compliant single-page PDF               │
└─────────────────────────────────────────────────────────────────┘
```

## Quick Start

### Prerequisites

- [Claude Code](https://claude.ai/code) CLI
- Python 3.13+ (for PDF generation)
- Anthropic API key

### Installation

```bash
# Clone and navigate
git clone https://github.com/RonHachmon/resumer-generator.git
cd resumer-generator

# Create virtual environment and install PDF dependencies
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate  # macOS/Linux

pip install -e .
```

### Setup Your Profile

Edit the files in `profiles/` with your own information (see Profile Structure below).

### Generate a Resume

In Claude Code, run:

```
/generate-resume <job-url-or-pasted-description>
```

The skill will guide you through each step with interactive checkpoints.

## Profile Structure

```
profiles/
├── profile.md           # Contact info and summary
├── experience/          # One file per job
│   └── company-name.md
├── projects/            # One file per project
│   └── project-name.md
├── education/           # One file per degree
│   └── university.md
├── skills.md            # Skills grouped by category
└── certifications.md    # Professional certifications
```

### Example: Experience File

```yaml
---
company: Acme Corp
title: Senior Software Engineer
location: San Francisco, CA
start_date: 2022-01
end_date: present
employment_type: full-time
---

- Led migration to microservices, reducing deployment time by 60%
- Built real-time analytics pipeline processing 1M events/day
- Mentored 3 junior engineers through technical growth plans
```

### Example: Skills File

```markdown
## Programming Languages
Python, TypeScript, Go, SQL

## Cloud & Infrastructure
AWS, Docker, Kubernetes, Terraform
```

### Example: Certifications File

```yaml
---
certifications:
  - name: AWS Solutions Architect Professional
    issuer: Amazon Web Services
    issue_date: 2023-06
    credential_id: ABC123XYZ

  - name: Certified Kubernetes Administrator
    issuer: CNCF
    issue_date: 2023-01
---
```

## Review Loop

The Reviewer Agent checks quality and handles issues:

- **Minor issues**: Formatting, wording tweaks → Auto-fixed, loops back to Writer (max 3x)
- **Major issues**: Missing critical keywords, wrong experience → User decides how to proceed

## Project Structure

```
profiles/                        # Your profile data
templates/                       # HTML/CSS resume template
output/                          # Generated resumes (gitignored)
.claude/
├── agents/                      # Agent definitions
│   ├── job-parser.md
│   ├── resume-matcher.md
│   ├── resume-writer.md
│   └── resume-reviewer.md
└── skills/
    └── generate-resume/
        ├── SKILL.md             # Skill orchestration logic
        └── scripts/
            ├── html_to_pdf.py   # WeasyPrint PDF generator
            └── merge_pdfs.py    # Append gradesheet to PDF
```

## Tech Stack

| Component | Purpose |
|-----------|---------|
| **Claude Code** | Skill and agent orchestration |
| **weasyprint** | HTML/CSS to PDF conversion |
| **pyyaml** | YAML frontmatter parsing |
| **pdfplumber** | PDF text extraction for ATS verification |

## Troubleshooting

**PDF Generation Fails (Page Overflow)**

The system auto-trims content up to 3 times. If it still fails:
- Reduce bullet points per experience in your profile
- Select fewer experiences/projects at the matching checkpoint

**Missing WeasyPrint Dependencies (Linux/macOS)**
```bash
# Ubuntu/Debian
sudo apt install libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0

# macOS
brew install pango libffi
```

## License

MIT
