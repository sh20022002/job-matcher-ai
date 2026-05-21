# Resume Quality Checker - Quick Reference

## Quick Start

### Basic Check
```python
from backend.services.resume_quality_checker import ResumeQualityAgent

agent = ResumeQualityAgent()
report = agent.evaluate_resume(resume)
print(f"Score: {report['overall_score']}/100")
```

### Via API
```bash
curl -X POST http://localhost:8000/api/quality/check-quality \
  -H "Content-Type: application/json" \
  -d '{"resume_id": "123", "resume_content": {...}}'
```

---

## Quality Levels

| Level | Score | Meaning |
|-------|-------|---------|
| 🟢 Excellent | 90-100 | Ready to submit |
| 🟢 Good | 75-89 | Minor tweaks needed |
| 🟡 Fair | 60-74 | Address suggestions |
| 🔴 Poor | 40-59 | Major revisions |
| 🔴 Critical | 0-39 | Complete rewrite |

---

## Score Breakdown

```
Overall Score = 
  - Completeness (20%)
  - Formatting (15%)
  - Content (35%)
  - Skills (15%)
  - Experience (10%)
  - ATS Optimization (5%)
```

---

## Common Issues & Fixes

### 1. Low Completeness (Missing Sections)
```
❌ Missing phone number
✅ Add: "phone": "+1-555-0000"

❌ No professional summary
✅ Add 2-3 sentence overview

❌ Empty skills/experience
✅ Fill with relevant data
```

### 2. Poor Formatting
```
❌ "2020" and "01/15/2021" (inconsistent dates)
✅ Use single format: "2020" or "01/15/2021"

❌ "JOHN SMITH" and "Jane Smith" (inconsistent caps)
✅ Use consistent capitalization

❌ "Sr. Developer" vs "Senior Developer"
✅ Pick one format and use consistently
```

### 3. Generic Content
```
❌ "Responsible for developing software"
✅ "Developed microservices reducing latency by 60%"

❌ "Worked on various projects"
✅ "Led team of 5 to deliver 3 major features"

❌ "Good communication skills"
✅ "Presented quarterly roadmaps to 50+ stakeholders"
```

### 4. Weak Skills
```
❌ Generic: "Computer", "Coding", "IT"
✅ Specific: "Python", "React", "MongoDB"

❌ Soft skills only: "Communication", "Leadership"
✅ Mix: Technical + soft skills with proof
```

### 5. Poor Experience
```
❌ "Worked on projects"
✅ "Led development of X feature, resulting in Y% improvement"

❌ No metrics
✅ Quantify: "Reduced costs by $50K", "Served 1000+ users"

❌ Starts with: "Responsible for"
✅ Starts with: "Designed", "Built", "Led", "Optimized"
```

### 6. ATS Issues
```
❌ Special chars: "©2024 • Developer • Expert"
✅ Plain text: "2024 Developer Expert"

❌ Table/graphics
✅ Simple text-based layout

❌ Missing keywords
✅ Include terms from job description
```

---

## API Reference

### Endpoints Quick List

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/quality/check-quality` | Full assessment |
| POST | `/api/quality/check-pdf-quality` | Extract & check PDF |
| POST | `/api/quality/improvement-plan` | Get improvement phases |
| POST | `/api/quality/section-score/{section}` | Check one section |
| GET | `/api/quality/comparison/{id1}/{id2}` | Compare two resumes |
| POST | `/api/quality/batch-check` | Check multiple |

---

## Response JSON Structure

```json
{
  "overall_score": 78,
  "quality_level": "good",
  "summary": "Your resume is good...",
  "section_scores": {
    "completeness": 90,
    "formatting": 75,
    "content": 72,
    "skills": 80,
    "experience": 70,
    "ats_optimization": 65
  },
  "critical_issues": ["Missing phone"],
  "warnings": ["Generic text"],
  "suggestions": ["Add metrics"],
  "strengths": ["Good skills"],
  "action_items": [
    {"priority": "critical", "action": "Add phone"},
    {"priority": "high", "action": "Be more specific"}
  ]
}
```

---

## Key Metrics Checked

### Completeness
- [ ] Name present and reasonable length
- [ ] Email, phone, location filled
- [ ] Professional summary (not empty)
- [ ] Skills section (at least 5)
- [ ] Work experience (at least 1 entry)
- [ ] Education information

### Formatting
- [ ] Dates in consistent format
- [ ] Capitalization consistency
- [ ] Summary length 20-100 words
- [ ] Reasonable line lengths
- [ ] Professional appearance

### Content Quality
- [ ] No generic phrases
- [ ] Spelling/grammar check
- [ ] Action-oriented language
- [ ] No weak words
- [ ] No repetition
- [ ] Typo-free

### Skills
- [ ] 5+ total skills
- [ ] No vague skills
- [ ] Relevant to industry
- [ ] Good category mix
- [ ] Modern technologies

### Experience
- [ ] 1+ entry minimum
- [ ] Descriptive content
- [ ] Action verb starts
- [ ] Quantifiable results
- [ ] Clear achievements

### ATS Optimization
- [ ] No problematic characters
- [ ] Keywords present
- [ ] Standard headers
- [ ] No complex formatting
- [ ] Complete information

---

## Improvement Priority

### Phase 1: Critical (Must Do)
- Add missing contact info
- Fix spelling/grammar
- Complete empty sections
- Remove special characters

### Phase 2: Important (Should Do)
- Make generic text specific
- Add quantifiable results
- Use action verbs
- Improve formatting

### Phase 3: Nice-to-Have (Optional)
- Add more skills
- Expand descriptions
- Add metrics to all items
- Polish formatting

---

## Usage Patterns

### Check & Report
```python
agent = ResumeQualityAgent()
report = agent.evaluate_resume(resume)
print(f"Score: {report['overall_score']}")
```

### Get Plan
```python
plan = agent.get_improvement_plan(resume)
for phase in plan['phases']:
    print(f"Phase: {phase['phase']}")
```

### Track Progress
```python
before = agent.evaluate_resume(old)['overall_score']
after = agent.evaluate_resume(new)['overall_score']
print(f"Improved by: {after - before} points")
```

### Batch Check
```python
for resume in resumes:
    report = agent.evaluate_resume(resume)
    if report['overall_score'] < 75:
        print(f"Needs improvement")
```

---

## Examples

### Excellent Resume (90+)
✅ Complete all sections
✅ Professional summary with 3+ sentences
✅ 10+ relevant skills
✅ 2+ years experience with metrics
✅ Clear education
✅ Action verbs throughout
✅ Quantifiable achievements
✅ Professional formatting

### Good Resume (75-89)
✅ All required sections present
✅ Good professional summary
✅ 8+ relevant skills
✅ Work experience with some metrics
✅ Education included
✅ Mostly action verbs
✅ Good formatting

### Fair Resume (60-74)
⚠️ Some missing sections
⚠️ Basic professional summary
⚠️ 5-8 skills listed
⚠️ Experience descriptions present
⚠️ Formatting issues
⚠️ Some generic language

### Poor Resume (40-59)
❌ Multiple missing sections
❌ No professional summary
❌ Vague skills
❌ Generic experience
❌ Formatting problems
❌ Spelling/grammar issues

### Critical Resume (0-39)
❌ Most sections missing
❌ Very little content
❌ No professional presentation
❌ Major errors
❌ Needs complete rewrite

---

## Development Integration

### Include in FastAPI App
```python
from backend.api.quality_checking_routes import router as quality_router

app.include_router(quality_router)
# Endpoints now available!
```

### Integrate with Claude Service
```python
from backend.services.claude_service import ClaudeService

service = ClaudeService()
tailored = service.tailor_resume(...)
quality = service.check_quality(tailored)
```

### Run Tests
```bash
pytest tests/test_quality_checker.py -v
```

---

## Performance Tips

1. **Cache Results**: Store scores for unchanged resumes
2. **Batch Processing**: Check multiple resumes together
3. **Async Checks**: Process large batches asynchronously
4. **Partial Checks**: Check specific sections only if needed

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Low score on good resume | It might be too generic - add metrics |
| Missing critical issue | Check resume structure is valid JSON |
| Claude integration failing | Claude service optional - falls back fine |
| Slow processing | Check resume size, may need async |

---

## Next Steps

1. ✅ Check resume quality
2. ✅ Get improvement plan
3. ✅ Make improvements phase by phase
4. ✅ Verify improvement with new check
5. ✅ When ≥85, ready to submit

---

## Links

- 📖 [Full Guide](RESUME_QUALITY_CHECKER_GUIDE.md)
- 💻 [Examples](examples_quality_checking.py)
- 🧪 [Tests](tests/test_quality_checker.py)
- 📝 [API Routes](backend/api/quality_checking_routes.py)
- 🔧 [Implementation](backend/services/resume_quality_checker.py)
