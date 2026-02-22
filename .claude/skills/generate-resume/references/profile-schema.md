# Profile Data Schema

## File Locations
| File | Purpose |
|------|---------|
| `profiles/profile.md` | Contact info (YAML) + summary (body) |
| `profiles/skills.md` | Skills by category (headers + lists) |
| `profiles/experience/*.md` | Work history (YAML + bullets) |
| `profiles/education/*.md` | Education (YAML) |
| `profiles/projects/*.md` | Projects (YAML + description) |
| `profiles/certifications.md` | Certifications list |

## Profile.md
```yaml
---
name: string (required)
email: string
phone: string
location: string
linkedin: URL
github: URL
website: URL
---
Summary paragraph (markdown body)
```

## Experience Files
```yaml
---
company: string (required)
title: string (required)
start_date: YYYY-MM
end_date: YYYY-MM | "Present"
location: string
tags: [string]  # Technologies used
---
- Bullet point achievements (markdown body)
```

## Education Files
```yaml
---
institution: string (required)
degree: string (required)
field_of_study: string
end_date: YYYY-MM
gpa: number
---
Optional description
```

## Project Files
```yaml
---
name: string (required)
tags: [string]
url: URL
date: YYYY-MM
---
Project description paragraph
```

## Skills.md Format
```markdown
# Skills

## Category Name
- Skill 1
- Skill 2
```
