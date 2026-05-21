# Resume Quality Checker Agent - User Guide

## Overview

The Resume Quality Checker Agent is an intelligent system that analyzes resumes and provides comprehensive quality assessments, detailed feedback, and actionable improvement suggestions.

## Features

### Quality Assessment
- **Overall Score (0-100)** - Comprehensive quality rating
- **Quality Level** - Excellent, Good, Fair, Poor, or Critical
- **Section Scores** - Individual scores for key areas:
  - Completeness (20%)
  - Formatting (15%)
  - Content Quality (35%)
  - Skills (15%)
  - Experience (10%)
  - ATS Optimization (5%)

### Feedback Types
1. **Critical Issues** - Must fix before submitting
2. **Warnings** - Should address these
3. **Suggestions** - Nice-to-have improvements
4. **Strengths** - Positive aspects to leverage

### Quality Metrics Checked
- ✅ Section completeness (name, contact, summary, skills, experience, education)
- ✅ Formatting consistency (dates, capitalization, spacing)
- ✅ Content quality (generic vs specific, spelling, grammar)
- ✅ Skills diversity and relevance
- ✅ Experience quality (quantifiable results, action verbs)
- ✅ ATS optimization (special characters, keywords, headers)

## Quality Scoring

### Score Ranges

| Score | Level | Status |
|-------|-------|--------|
| 90-100 | Excellent | Ready to submit |
| 75-89 | Good | Minor improvements needed |
| 60-74 | Fair | Address key suggestions |
| 40-59 | Poor | Major revisions needed |
| 0-39 | Critical | Significant work required |

## API Endpoints

### 1. Check Resume Quality
```bash
POST /api/quality/check-quality
```

**Request:**
```json
{
  "resume_id": "resume_123",
  "resume_content": {
    "name": "John Doe",
    "contact": {"email": "john@example.com", ...},
    "summary": "...",
    "skills": [...],
    "experience": [...],
    "education": [...]
  }
}
```

**Response:**
```json
{
  "overall_score": 78,
  "quality_level": "good",
  "summary": "Your resume is good (78/100). With a few improvements, it can be excellent.",
  "section_scores": {
    "completeness": 90,
    "formatting": 75,
    "content": 72,
    "skills": 80,
    "experience": 70,
    "ats_optimization": 65
  },
  "critical_issues": [
    "Missing phone number in contact information"
  ],
  "warnings": [
    "Summary could be more specific",
    "Some experience descriptions lack quantifiable results"
  ],
  "suggestions": [
    "Start experience descriptions with action verbs",
    "Add more technical skills relevant to target role",
    "Include specific metrics in achievements"
  ],
  "strengths": [
    "Complete education information",
    "Good skill diversity"
  ],
  "action_items": [
    {
      "priority": "critical",
      "action": "Missing phone number in contact information"
    },
    {
      "priority": "high",
      "action": "Summary could be more specific"
    },
    {
      "priority": "medium",
      "action": "Start experience descriptions with action verbs"
    }
  ]
}
```

### 2. Check PDF Quality (Extract + Assess)
```bash
POST /api/quality/check-pdf-quality
Content-Type: multipart/form-data

[Upload resume.pdf]
```

### 3. Get Improvement Plan
```bash
POST /api/quality/improvement-plan
```

**Response:**
```json
{
  "current_score": 65,
  "goal_score": 90,
  "estimated_improvement": 25,
  "timeline": {
    "phase_1": "3-4 hours",
    "phase_2": "2-3 hours"
  },
  "phases": [
    {
      "phase": "Phase 1: Fix Critical Issues",
      "focus": ["Missing phone number", "Spelling errors"],
      "priority": "must-do"
    },
    {
      "phase": "Phase 2: Address Warnings",
      "focus": ["Improve summary specificity"],
      "priority": "important"
    },
    {
      "phase": "Phase 3: Implement Suggestions",
      "focus": ["Add action verbs", "Include metrics"],
      "priority": "nice-to-have"
    }
  ]
}
```

### 4. Check Specific Section
```bash
POST /api/quality/section-score/{section}
```

**Sections:** `completeness`, `formatting`, `content`, `skills`, `experience`, `ats_optimization`

### 5. Compare Two Resumes
```bash
GET /api/quality/comparison/{resume_id_1}/{resume_id_2}
```

### 6. Batch Check Multiple Resumes
```bash
POST /api/quality/batch-check

[
  { "resume": {...} },
  { "resume": {...} },
  { "resume": {...} }
]
```

## Usage Examples

### Example 1: Basic Quality Check
```python
from backend.services.resume_quality_checker import ResumeQualityAgent
from backend.services.pdf_extractor import PDFResumeExtractor

# Extract resume
resume = PDFResumeExtractor.extract_from_pdf("resume.pdf")

# Check quality
agent = ResumeQualityAgent()
report = agent.evaluate_resume(resume)

# Access results
print(f"Score: {report['overall_score']}/100")
print(f"Level: {report['quality_level']}")
print(f"Issues: {report['critical_issues']}")
print(f"Suggestions: {report['suggestions']}")
```

### Example 2: Get Improvement Plan
```python
# Get phased improvement plan
plan = agent.get_improvement_plan(resume)

print(f"Current: {plan['current_score']}")
print(f"Goal: {plan['goal_score']}")
print(f"Improvement: {plan['estimated_improvement']} points")

for phase in plan['phases']:
    print(f"\n{phase['phase']}")
    print(f"Focus: {phase['focus']}")
    print(f"Priority: {phase['priority']}")
```

### Example 3: Section-by-Section Analysis
```python
# Check specific sections
for section in ["completeness", "formatting", "content", "skills", "experience"]:
    score = report['section_scores'][section]
    print(f"{section.capitalize()}: {score}/100")
```

### Example 4: Compare Versions
```python
# Check before and after
report_before = agent.evaluate_resume(old_resume)
report_after = agent.evaluate_resume(new_resume)

improvement = report_after['overall_score'] - report_before['overall_score']
print(f"Improvement: {improvement:+d} points")
```

## Quality Checks Explained

### 1. Completeness (20%)
Checks if all required sections are present and filled:
- ✓ Name
- ✓ Contact information (email, phone, location)
- ✓ Professional summary
- ✓ Skills section
- ✓ Work experience
- ✓ Education

### 2. Formatting (15%)
Validates consistent formatting:
- ✓ Name length and capitalization
- ✓ Consistent date formats
- ✓ Professional summary length (20-100 words)
- ✓ Proper use of bullet points
- ✓ Line length reasonableness

### 3. Content Quality (35%)
Assesses content effectiveness:
- ✓ Avoids generic phrases ("responsible for", "worked on")
- ✓ Spelling and grammar
- ✓ Action-oriented language
- ✓ Avoids weak words ("very", "really", "quite")
- ✓ No repetitive content
- ✓ Minimal typos

### 4. Skills (15%)
Evaluates skills section:
- ✓ Sufficient number of skills (5+)
- ✓ Relevant to industry
- ✓ Not vague or generic
- ✓ Good category diversity (programming, web, databases, etc.)

### 5. Experience (10%)
Checks work experience quality:
- ✓ Sufficient experience entries (1+)
- ✓ Descriptive content
- ✓ Starts with action verbs
- ✓ Quantifiable results (metrics, percentages)

### 6. ATS Optimization (5%)
Ensures compatibility with Applicant Tracking Systems:
- ✓ No problematic special characters
- ✓ Sufficient keywords
- ✓ Proper section headers
- ✓ No complex formatting/tables
- ✓ Complete header information

## Common Issues & Solutions

### Issue: Low Completeness Score
**Solution:** Add missing sections
- [ ] Add phone number to contact info
- [ ] Write professional summary (2-3 sentences)
- [ ] List relevant skills
- [ ] Add work experience descriptions
- [ ] Include education details

### Issue: Poor Content Quality
**Solution:** Improve language
- [ ] Replace generic phrases with specific achievements
- [ ] Start experience with action verbs
- [ ] Add quantifiable results
- [ ] Remove redundant information

Example transformations:
```
❌ "Responsible for developing software"
✅ "Developed microservices that improved response time by 40%"

❌ "Worked on various projects"
✅ "Led team of 5 to deliver 3 major features, increasing user engagement by 35%"

❌ "Good communication skills"
✅ "Presented quarterly roadmaps to 50+ stakeholders"
```

### Issue: Low ATS Score
**Solution:** Optimize for parsing
- [ ] Remove special characters (©, ®, ™, •)
- [ ] Use standard section headers
- [ ] Avoid tables and complex formatting
- [ ] Include technical keywords
- [ ] Use standard fonts

### Issue: Weak Skills Section
**Solution:** Improve skill descriptions
- [ ] Add 5-10 more specific skills
- [ ] Remove vague skills
- [ ] Include industry-relevant technologies
- [ ] Categorize by type

## Improvement Workflow

### Step 1: Get Baseline Score
```python
initial_report = agent.evaluate_resume(resume)
print(f"Current score: {initial_report['overall_score']}")
```

### Step 2: Get Improvement Plan
```python
plan = agent.get_improvement_plan(resume)
for phase in plan['phases']:
    print(f"\n{phase['phase']} ({phase['priority']})")
    for item in phase['focus']:
        print(f"  - {item}")
```

### Step 3: Make Changes
- Focus on Phase 1 critical issues first
- Then Phase 2 warnings
- Finally Phase 3 suggestions

### Step 4: Verify Improvements
```python
updated_report = agent.evaluate_resume(updated_resume)
improvement = updated_report['overall_score'] - initial_report['overall_score']
print(f"New score: {updated_report['overall_score']} (+{improvement})")
```

## Advanced Features

### Batch Processing
```python
resumes = [resume1, resume2, resume3]
results = agent.batch_check_quality(resumes)

for result in results:
    print(f"{result['id']}: {result['score']}/100")
```

### Track Multiple Versions
```python
versions = [v1, v2, v3, v4, v5]
for i, version in enumerate(versions):
    score = agent.evaluate_resume(version)['overall_score']
    print(f"Version {i+1}: {score}/100")
```

### Integration with Tailoring
```python
# After tailoring resume for a job
tailored = engine.tailor_for_job(resume, job_desc, skills)

# Check quality of tailored version
quality = agent.evaluate_resume(tailored['tailored_data'])

if quality['overall_score'] < 75:
    print("Tailored resume needs improvement")
else:
    print("Tailored resume is ready to submit!")
```

## Best Practices

### 1. Use Action Verbs
Start descriptions with strong action verbs:
- Achieved, Built, Created, Designed, Developed
- Led, Managed, Optimized, Transformed, Upgraded

### 2. Include Metrics
- Quantify achievements: "Increased by 25%", "Reduced costs by $50K"
- Specify scale: "Led team of 10", "Served 1000+ customers"
- Include impact: "Improved user engagement by 40%"

### 3. Be Specific
- Replace "Computer Skills" with specific languages/tools
- Replace "Good Communicator" with specific presentations
- Replace "Team Player" with specific collaboration results

### 4. Optimize for ATS
- Use standard section headers
- Avoid special characters and graphics
- Use keywords from job description
- Stick to standard formatting

### 5. Keep It Concise
- Professional summary: 2-3 sentences
- Each experience: 2-4 bullet points
- Fit on 1-2 pages
- Remove information older than 10 years

## Testing Quality Checks

```bash
# Run quality checker tests
pytest tests/test_quality_checker.py -v

# Run specific test
pytest tests/test_quality_checker.py::TestResumeQualityChecker::test_excellent_resume_scores_high -v
```

## Integration with Job Matching

The quality checker integrates with the job matching system:

1. **Upload Resume** → Extract and score
2. **Match Jobs** → Find matching opportunities
3. **Tailor Resume** → Customize for each job
4. **Check Quality** → Ensure tailored version is good
5. **Apply** → Submit when quality meets threshold

## API Integration Example

```python
from fastapi import FastAPI
from backend.api.quality_checking_routes import router as quality_router

app = FastAPI()
app.include_router(quality_router)

# Now available:
# POST /api/quality/check-quality
# POST /api/quality/check-pdf-quality
# POST /api/quality/improvement-plan
# GET /api/quality/comparison/{id1}/{id2}
# POST /api/quality/batch-check
```

## Support & Troubleshooting

### Question: My resume scores low but I think it's good?
**Answer:** The checker uses industry standards. Even good resumes can improve. Focus on:
- Adding quantifiable metrics
- Using action verbs
- Being more specific about achievements

### Question: Can the quality checker work without Claude?
**Answer:** Yes! The quality checker is standalone. Claude integration is optional for enhanced AI insights.

### Question: How is the overall score calculated?
**Answer:** Weighted average of section scores:
- Completeness (20%)
- Formatting (15%)
- Content (35%)
- Skills (15%)
- Experience (10%)
- ATS Optimization (5%)

### Question: What's the fastest way to improve?
**Answer:** Follow the improvement plan phases in order, starting with critical issues.
