# Resume Tailoring System - Quick Reference Guide

## Installation & Setup

### 1. Required Dependencies (Already Installed)
```bash
pip install anthropic PyPDF2
```

### 2. Environment Variables
```
CLAUDE_API_KEY=your-api-key-here
DATABASE_URL=mongodb://...
```

## Quick Start Examples

### Example 1: Extract and Tailor a Single Resume
```python
from backend.services.pdf_extractor import PDFResumeExtractor
from backend.services.resume_tailor_engine import TailorEngine

# Extract resume
resume = PDFResumeExtractor.extract_from_pdf("path/to/resume.pdf")

# Create tailor engine
engine = TailorEngine()

# Tailor for a job
result = engine.tailor_for_job(
    base_resume=resume,
    job_description="Backend developer role requiring Python and MongoDB",
    matched_skills=["Python", "MongoDB", "Docker"]
)

# Get tailored resume
print(result['rendered_text'])  # Ready to save as file
```

### Example 2: Generate Multiple Tailored Versions
```python
from backend.services.resume_tailor_engine import TailorEngine

jobs = [
    {
        "title": "Backend Developer",
        "description": "Python/MongoDB role",
        "matched_skills": ["Python", "MongoDB"]
    },
    {
        "title": "Frontend Developer", 
        "description": "React/JavaScript role",
        "matched_skills": ["JavaScript", "React"]
    }
]

engine = TailorEngine()
results = engine.generate_multiple_tailored_versions(resume, jobs)

for result in results:
    print(f"Job: {result['job_title']}")
    print(f"File: tailored_{result['job_title']}.txt")
    # Save result['rendered_text'] to file
```

### Example 3: With AI Enhancement
```python
from backend.services.claude_service import ClaudeService
from backend.services.resume_tailor_engine import TailorEngine

# Initialize with Claude
api_key = "your-api-key"
claude = ClaudeService(api_key)
engine = TailorEngine(claude_service=claude)

# Tailor with AI enhancement
result = engine.tailor_for_job(
    base_resume=resume,
    job_description="Senior full-stack engineer",
    matched_skills=["Python", "JavaScript", "React", "MongoDB"]
)
```

## API Endpoints Quick Reference

### Single Resume Tailoring
```bash
curl -X POST http://localhost:8000/api/tailoring/tailor-single \
  -H "Content-Type: application/json" \
  -d '{
    "resume_id": "uploaded_resume_123",
    "job_title": "Backend Developer",
    "job_description": "Looking for Python developer...",
    "company": "Tech Corp",
    "matched_skills": ["Python", "MongoDB", "Docker"]
  }'
```

### Batch Tailoring
```bash
curl -X POST http://localhost:8000/api/tailoring/tailor-batch \
  -H "Content-Type: application/json" \
  -d '{
    "resume_id": "uploaded_resume_123",
    "jobs": [
      {
        "job_title": "Backend Dev",
        "job_description": "...",
        "company": "Company A",
        "matched_skills": ["Python", "MongoDB"]
      },
      {
        "job_title": "Frontend Dev",
        "job_description": "...",
        "company": "Company B",
        "matched_skills": ["JavaScript", "React"]
      }
    ]
  }'
```

## Key Classes Reference

### TailorEngine
```python
class TailorEngine:
    def __init__(self, claude_service=None):
        """Initialize with optional Claude service"""
    
    def tailor_for_job(self, base_resume, job_description, matched_skills):
        """Tailor resume for single job"""
        
    def generate_multiple_tailored_versions(self, base_resume, jobs):
        """Generate versions for multiple jobs"""
```

### ResumeTemplateInjector
```python
class ResumeTemplateInjector:
    def render(self, data):
        """Render template with data"""
    
    @staticmethod
    def create_tailored_data(base_resume, tailored_sections=None):
        """Prepare data for template rendering"""
    
    @staticmethod
    def format_skills(skills):
        """Format skill list"""
```

### ResumePlaceholders
```python
class ResumePlaceholders:
    NAME = "{{NAME}}"
    EMAIL = "{{EMAIL}}"
    PHONE = "{{PHONE}}"
    SUMMARY = "{{SUMMARY}}"
    PROGRAMMING_LANGUAGES = "{{PROGRAMMING_LANGUAGES}}"
    SKILLS = "{{SKILLS}}"
    PROJECTS = "{{PROJECTS}}"
    EXPERIENCE = "{{EXPERIENCE}}"
    # ... and more
```

## Placeholder Reference

| Placeholder | Purpose | Example |
|------------|---------|---------|
| `{{NAME}}` | Full name | Shmuel Toren |
| `{{EMAIL}}` | Email | shmuel@example.com |
| `{{PHONE}}` | Phone | +972-544-381-0045 |
| `{{LOCATION}}` | Location | Shilo, Israel |
| `{{OBJECTIVE}}` | Career objective | Seeking backend role |
| `{{SUMMARY}}` | Professional summary | Experienced developer... |
| `{{PROGRAMMING_LANGUAGES}}` | Programming skills | Python, JavaScript, Java |
| `{{SKILLS}}` | All skills | Listed with bullets |
| `{{PROJECTS}}` | Project list | - Project A\n- Project B |
| `{{EXPERIENCE}}` | Work experience | - Company A (2020-2023) |
| `{{EDUCATION}}` | Education | - BS Computer Science |

## Common Tasks

### Task 1: Save Tailored Resume to File
```python
result = engine.tailor_for_job(resume, job_desc, matched_skills)

with open("tailored_resume.txt", "w") as f:
    f.write(result['rendered_text'])
```

### Task 2: Convert to PDF
```python
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

result = engine.tailor_for_job(resume, job_desc, matched_skills)

c = canvas.Canvas("tailored_resume.pdf", pagesize=letter)
c.drawString(50, 750, result['rendered_text'])
c.save()
```

### Task 3: Create HTML Preview
```python
def text_to_html(text):
    html = "<pre>" + text.replace("<", "&lt;").replace(">", "&gt;") + "</pre>"
    return html

result = engine.tailor_for_job(resume, job_desc, matched_skills)
html_preview = text_to_html(result['rendered_text'])
```

### Task 4: Compare Multiple Versions
```python
results = engine.generate_multiple_tailored_versions(resume, jobs)

for result in results:
    print(f"\n=== {result['job_title']} ===")
    print(f"Matched Skills: {result['matched_skills']}")
    print(f"First 200 chars: {result['rendered_text'][:200]}")
```

### Task 5: Check Consistency
```python
# All tailored resumes should have same structure
for result in results:
    text = result['rendered_text']
    assert text.count("Curriculum Vitae") == 1
    assert text.count("Summary") == 1
    assert text.count("Skills") == 1
    assert text.count("Experience") == 1
    print(f"✓ {result['job_title']} structure OK")
```

## Testing

### Run All Tests
```bash
pytest tests/test_tailor_engine.py -v
pytest tests/test_resume_templating.py -v
```

### Run Specific Test
```bash
pytest tests/test_tailor_engine.py::TestTailorEngine::test_tailor_engine_reorders_skills -v
```

### Run With Coverage
```bash
pytest tests/ --cov=backend/services/resume_tailor_engine --cov-report=html
```

## Troubleshooting

### Issue: Template not found
```python
# Solution: Provide full path
engine = TailorEngine(template_path="/full/path/to/template.html")
```

### Issue: Claude API errors
```python
# Solution: Use without Claude (heuristic mode)
engine = TailorEngine()  # No claude_service parameter
```

### Issue: Empty rendered resume
```python
# Solution: Check data dictionary has all required keys
data = ResumeTemplateInjector.create_tailored_data(base_resume)
print(data.keys())  # Verify all keys present
```

### Issue: Skills not reordering
```python
# Solution: Ensure matched_skills are in resume
resume_skills = set(resume.get('skills', []))
matched_skills = list(resume_skills & set(job_skills))
```

## Performance Tips

1. **Caching**: Store extracted resumes to avoid re-parsing PDFs
2. **Async**: Use async/await for batch processing
3. **Connection pooling**: Reuse Claude API connections
4. **Batch requests**: Process multiple jobs together

## Integration Checklist

- [ ] Import TailorEngine in your service
- [ ] Create engine instance (with/without Claude)
- [ ] Extract resume from PDF
- [ ] Match job skills
- [ ] Call `tailor_for_job()` or `generate_multiple_tailored_versions()`
- [ ] Save rendered output
- [ ] Convert to PDF/HTML if needed
- [ ] Store in database

## File Locations

```
Key files to reference:
• Engine: backend/services/resume_tailor_engine.py
• Examples: examples_resume_tailoring.py
• Guide: RESUME_TAILORING_GUIDE.md
• API: backend/api/resume_tailoring_routes.py
• Tests: tests/test_tailor_engine.py
```

## Resources

- Full Guide: `RESUME_TAILORING_GUIDE.md`
- Implementation Details: `RESUME_TAILORING_IMPLEMENTATION.md`
- System Architecture: `SYSTEM_ARCHITECTURE_VISUAL.md`
- Code Examples: `examples_resume_tailoring.py`
- API Routes: `backend/api/resume_tailoring_routes.py`

## Support

For issues or questions:
1. Check the full guide
2. Review code examples
3. Check test cases for usage patterns
4. See API route implementation
