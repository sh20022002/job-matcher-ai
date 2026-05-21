# Resume Tailoring & Placeholder Injection System

## Overview

The system now uses a **placeholder-based template engine** to tailor resumes for different job opportunities while maintaining consistent formatting and structure.

## Architecture

### Components

1. **ResumePlaceholders** - Defines all placeholder constants
2. **ResumeTemplateInjector** - Renders resume template with placeholder injection
3. **TailorEngine** - Tailors resumes for specific jobs with AI-powered or heuristic approaches
4. **ClaudeService** - Integrates with AI to provide intelligent tailoring

### How It Works

```
Base Resume
    ↓
TailorEngine
    ├─ Extract matched skills
    ├─ Reorder skills by relevance
    ├─ Get AI-tailored content (optional)
    └─ Inject into template
    ↓
ResumeTemplateInjector
    ├─ Fill placeholders
    ├─ Format sections
    └─ Render consistent resume
    ↓
Tailored Resume (same structure, different content)
```

## Key Features

### 1. Consistent Formatting

All tailored resumes maintain the same structure regardless of job:

```
Curriculum Vitae
├─ Header (Location, Contact)
├─ Summary
├─ Skills
├─ Languages
├─ Certifications
├─ Projects
└─ Experience
```

### 2. Placeholder Injection

Placeholders are injected for key resume sections:

```python
# Example placeholders
{{NAME}}
{{EMAIL}}
{{PHONE}}
{{SUMMARY}}
{{PROGRAMMING_LANGUAGES}}
{{MATCHED_SKILLS}}
```

### 3. Multiple Tailored Versions

Generate different versions of the same resume for different jobs:

```python
jobs = [
    {"title": "Backend Dev", "matched_skills": ["Python", "MongoDB"]},
    {"title": "Frontend Dev", "matched_skills": ["JavaScript", "React"]},
    {"title": "Full-Stack Dev", "matched_skills": ["Python", "JavaScript"]}
]

results = tailor_engine.generate_multiple_tailored_versions(base_resume, jobs)
# Returns 3 resumes with same structure, different content
```

## Usage Examples

### Basic Tailoring

```python
from backend.services.resume_tailor_engine import TailorEngine
from backend.services.claude_service import ClaudeService

# Initialize
claude_service = ClaudeService(api_key="your-key")
tailor_engine = TailorEngine(claude_service=claude_service)

# Tailor resume
result = tailor_engine.tailor_for_job(
    base_resume=parsed_resume,
    job_description="Backend role requiring Python and MongoDB",
    matched_skills=["Python", "MongoDB", "Docker"]
)

# Access results
print(result["rendered_text"])  # Ready to save as PDF
print(result["matched_skills"])  # Skills that were prioritized
```

### Generate Multiple Versions

```python
jobs = [
    {
        "title": "Python Developer",
        "description": "Need Python expertise",
        "matched_skills": ["Python", "MongoDB"]
    },
    {
        "title": "JavaScript Developer",
        "description": "React frontend role",
        "matched_skills": ["JavaScript", "React"]
    }
]

results = tailor_engine.generate_multiple_tailored_versions(base_resume, jobs)

for result in results:
    print(f"Job: {result['job_title']}")
    print(f"Skills: {result['matched_skills']}")
    print(f"Resume: {result['rendered_text']}\n")
```

### Using Without Claude (Heuristic Tailoring)

```python
# Create engine without Claude service
tailor_engine = TailorEngine()

# Will use heuristic approach to reorder skills
result = tailor_engine.tailor_for_job(
    base_resume=parsed_resume,
    job_description="Any description",
    matched_skills=["Python", "JavaScript"]
)
```

## Placeholder Reference

| Placeholder | Description | Example |
|------------|-------------|---------|
| `{{NAME}}` | Full name | "Shmuel Toren" |
| `{{EMAIL}}` | Email address | "shmuel@example.com" |
| `{{PHONE}}` | Phone number | "(+972) 544-381-0045" |
| `{{LOCATION}}` | City/Location | "Shilo, Israel" |
| `{{OBJECTIVE}}` | Career objective | "Seeking backend role" |
| `{{SUMMARY}}` | Professional summary | "Experienced developer..." |
| `{{PROGRAMMING_LANGUAGES}}` | Skill list | "Python, JavaScript, Java" |
| `{{WEB_DEVELOPMENT}}` | Web skills | "React, HTML5" |
| `{{DATABASE}}` | Database skills | "MongoDB, PostgreSQL" |
| `{{VERSION_CONTROL}}` | VCS skills | "Git, GitHub" |
| `{{DEVOPS}}` | DevOps skills | "Docker, Kubernetes" |
| `{{TESTING}}` | Testing frameworks | "Jest, PyTest" |
| `{{PROJECTS}}` | Project list | "- Project A\n- Project B" |
| `{{EXPERIENCE}}` | Experience entries | "- Role at Company" |

## Data Flow

### Resume Tailoring Pipeline

```
1. Parse PDF Resume
   ↓
2. Extract Resume Content (name, email, skills, etc.)
   ↓
3. Match Job Requirements
   ├─ Compare resume skills with job requirements
   ├─ Generate match score
   └─ Identify matched_skills list
   ↓
4. Tailor Resume
   ├─ Call TailorEngine.tailor_for_job()
   ├─ AI generates improved summary/objective (optional)
   ├─ Reorder skills by job relevance
   └─ Format for template injection
   ↓
5. Render Template
   ├─ Fill all placeholders with tailored data
   ├─ Maintain consistent structure
   └─ Output formatted resume text
   ↓
6. Generate Output
   ├─ Save as text
   ├─ Convert to PDF
   └─ Store metadata (job title, matched skills, etc.)
```

## Consistency Features

### 1. Structure Preservation

Same sections in same order regardless of tailoring:
- Header
- Summary
- Skills
- Languages
- Certifications
- Projects
- Experience

### 2. Format Consistency

- Same font and spacing
- Consistent bullet points
- Aligned section headers
- Proper indentation

### 3. Content Injection

Only content changes, never structure:
- Reorder skills based on match relevance
- Update summary to emphasize job-relevant experience
- Prioritize relevant certifications and projects
- Keep all sections in place

## Testing

Comprehensive tests ensure consistency:

```bash
# Run template tests
pytest tests/test_resume_templating.py -v

# Run tailor engine tests
pytest tests/test_tailor_engine.py -v

# Run all tests
pytest tests/ -v
```

Key test scenarios:
- ✅ Template renders all placeholders correctly
- ✅ Empty fields handled gracefully
- ✅ Multiple resumes maintain identical structure
- ✅ Skills properly reordered by relevance
- ✅ Placeholder injection consistent across tailorings

## API Integration

### Resume Tailoring Endpoint

```python
@app.post("/api/tailor-resume")
async def tailor_resume(job_data: dict):
    """
    Tailor resume for a specific job
    
    Request:
    {
        "resume_id": "uploaded_resume_id",
        "job_description": "Job posting text",
        "company": "Company name",
        "job_title": "Position title"
    }
    
    Response:
    {
        "tailored_resume": "text content",
        "matched_skills": ["Python", "MongoDB"],
        "changes_made": ["Reordered skills", "Updated summary"],
        "download_url": "/api/download-resume/xyz"
    }
    """
```

### Batch Tailoring Endpoint

```python
@app.post("/api/tailor-resume-batch")
async def tailor_resume_batch(jobs: list):
    """
    Generate multiple tailored versions for different jobs
    
    Request:
    {
        "resume_id": "uploaded_resume_id",
        "jobs": [
            {
                "title": "Backend Dev",
                "description": "Job posting text",
                "company": "Company A"
            },
            {
                "title": "Frontend Dev",
                "description": "Job posting text",
                "company": "Company B"
            }
        ]
    }
    
    Response:
    {
        "resumes": [
            {
                "job_title": "Backend Dev",
                "tailored_resume": "text content",
                "matched_skills": ["Python", "MongoDB"],
                "download_url": "/api/download-resume/abc"
            },
            ...
        ]
    }
    """
```

## Benefits

1. **Consistency** - All tailored resumes look and feel identical
2. **Efficiency** - Quickly generate multiple versions
3. **AI-Powered** - Claude enhances tailoring quality
4. **Fallback** - Works with or without AI
5. **Maintainability** - Centralized template management
6. **Testable** - Comprehensive test coverage ensures quality

## Future Enhancements

- PDF formatting preserved during tailoring
- Interactive preview of changes
- A/B testing different tailoring strategies
- Machine learning optimization of skill ordering
- Cover letter template integration
- ATS (Applicant Tracking System) optimization
