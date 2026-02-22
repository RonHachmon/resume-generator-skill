# Tailored Resume Generator

Skill-based resume generator using Claude Code agents. Generate ATS-optimized resumes tailored to specific job postings.

## Usage

Run the skill with a job posting:
```
/generate-resume <job-url-or-pasted-description>
```

## How It Works

1. **Job Parser Agent** - Extracts requirements, skills, and keywords from job posting
2. **Resume Matcher Agent** - Matches profile data to job requirements
3. **Resume Writer Agent** - Generates tailored HTML resume
4. **Resume Reviewer Agent** - Validates quality and ATS compatibility

## Project Structure

```
profiles/           # User profile markdown files
  profile.md        # Contact info and summary
  skills.md         # Technical skills
  certifications.md # Certifications
  experience/       # Work experience entries
  education/        # Education entries
  projects/         # Project entries
output/             # Generated resume PDFs
templates/          # HTML/CSS templates
.claude/
  agents/           # Agent definitions
  skills/           # Skill definitions
```

## Profile Format

Profile files use YAML frontmatter + markdown content. See `profiles/` for examples.

## Core Principles

- Stick strictly to task requests
- Ask about ambiguity, never assume
- Keep outputs concise
- Domain-agnostic skill extraction (not limited to predefined lists)
