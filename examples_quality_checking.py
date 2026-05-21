"""
Resume Quality Checker Usage Examples
Demonstrates how to use the quality checking agent
"""

from backend.services.resume_quality_checker import ResumeQualityAgent
from backend.services.pdf_extractor import PDFResumeExtractor
import json


def example_1_basic_quality_check():
    """Example 1: Basic quality assessment"""
    print("=" * 60)
    print("EXAMPLE 1: Basic Quality Check")
    print("=" * 60)
    
    # Sample resume
    resume = {
        "name": "Jane Smith",
        "contact": {
            "email": "jane@example.com",
            "phone": "555-123-4567",
            "location": "Seattle, WA"
        },
        "summary": "Full-stack developer with 3 years experience",
        "skills": ["Python", "JavaScript", "React", "MongoDB"],
        "experience": [
            {
                "position": "Developer",
                "company": "Tech Company",
                "start_date": "2021-01",
                "end_date": "Present",
                "description": "Built features for web application"
            }
        ],
        "education": [
            {
                "degree": "BS Computer Science",
                "institution": "State University",
                "graduation_date": "2020"
            }
        ]
    }
    
    # Create agent and check quality
    agent = ResumeQualityAgent()
    report = agent.evaluate_resume(resume)
    
    print(f"\n✓ Quality Assessment Complete\n")
    print(f"Overall Score: {report['overall_score']}/100")
    print(f"Quality Level: {report['quality_level'].upper()}")
    print(f"\nSummary: {report['summary']}\n")
    
    print("Section Scores:")
    for section, score in report['section_scores'].items():
        bar = "█" * (score // 10) + "░" * (10 - score // 10)
        print(f"  {section:20s} {bar} {score}/100")
    
    if report['critical_issues']:
        print(f"\n🔴 Critical Issues ({len(report['critical_issues'])}):")
        for issue in report['critical_issues']:
            print(f"  • {issue}")
    
    if report['warnings']:
        print(f"\n⚠️  Warnings ({len(report['warnings'])}):")
        for warning in report['warnings'][:3]:
            print(f"  • {warning}")
    
    if report['suggestions']:
        print(f"\n💡 Suggestions ({len(report['suggestions'])}):")
        for suggestion in report['suggestions'][:3]:
            print(f"  • {suggestion}")
    
    if report['strengths']:
        print(f"\n✨ Strengths ({len(report['strengths'])}):")
        for strength in report['strengths']:
            print(f"  • {strength}")
    
    return report


def example_2_improvement_plan():
    """Example 2: Get improvement plan"""
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Improvement Plan")
    print("=" * 60)
    
    resume = {
        "name": "John Developer",
        "contact": {"email": "john@example.com"},
        "summary": "Responsible for various tasks",
        "skills": ["Computer"],
        "experience": [
            {"position": "Worker", "company": "Company", "description": "Worked on things"}
        ]
    }
    
    agent = ResumeQualityAgent()
    plan = agent.get_improvement_plan(resume)
    
    print(f"\nCurrent Score: {plan['current_score']}/100")
    print(f"Goal Score: {plan['goal_score']}/100")
    print(f"Estimated Improvement: {plan['estimated_improvement']} points")
    print(f"\nEstimated Timeline:")
    for phase_name, duration in plan['timeline'].items():
        print(f"  {phase_name}: {duration}")
    
    print(f"\nImprovement Phases:")
    for i, phase in enumerate(plan['phases'], 1):
        print(f"\n  Phase {i}: {phase['phase']}")
        print(f"  Priority: {phase['priority']}")
        print(f"  Focus areas:")
        for focus in phase['focus'][:3]:
            print(f"    • {focus}")
    
    return plan


def example_3_section_comparison():
    """Example 3: Detailed section analysis"""
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Section-by-Section Analysis")
    print("=" * 60)
    
    resume = {
        "name": "Alice Engineer",
        "contact": {
            "email": "alice@example.com",
            "phone": "555-999-1234",
            "location": "San Francisco, CA"
        },
        "summary": "Senior engineer with 5+ years building scalable systems",
        "skills": [
            "Python", "JavaScript", "TypeScript", "React", "Node.js",
            "MongoDB", "PostgreSQL", "Docker", "Kubernetes", "AWS",
            "Git", "CI/CD", "Agile", "Scrum", "REST APIs"
        ],
        "experience": [
            {
                "position": "Senior Software Engineer",
                "company": "Tech Corp",
                "description": "Led team of 5 engineers. Designed microservices reducing latency by 60%."
            }
        ],
        "education": [
            {
                "degree": "BS Computer Science",
                "institution": "State University",
                "graduation_date": "2017"
            }
        ]
    }
    
    agent = ResumeQualityAgent()
    report = agent.evaluate_resume(resume)
    
    print(f"\nDetailed Section Analysis:\n")
    
    sections = [
        ("Completeness", "Checks all required sections present"),
        ("Formatting", "Validates consistent formatting"),
        ("Content", "Assesses content quality and clarity"),
        ("Skills", "Evaluates skills section"),
        ("Experience", "Checks work experience quality"),
        ("ATS Optimization", "Tests compatibility with ATS systems")
    ]
    
    for section_name, description in sections:
        section_key = section_name.lower().replace(" ", "_")
        score = report['section_scores'].get(section_key, 0)
        
        level = "Excellent" if score >= 85 else "Good" if score >= 70 else "Fair"
        print(f"{section_name}: {score}/100 ({level})")
        print(f"  └─ {description}")
        print()
    
    return report


def example_4_compare_versions():
    """Example 4: Compare multiple resume versions"""
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Compare Resume Versions")
    print("=" * 60)
    
    # Version 1: Initial resume
    v1 = {
        "name": "Developer",
        "contact": {"email": "dev@example.com"},
        "summary": "Worked on software projects",
        "skills": ["Computer"],
        "experience": [{"position": "Dev", "company": "Company", "description": "Various tasks"}]
    }
    
    # Version 2: After first round of improvements
    v2 = {
        "name": "Developer",
        "contact": {"email": "dev@example.com", "phone": "555-0000"},
        "summary": "Software engineer with 3 years experience building web applications",
        "skills": ["Python", "JavaScript", "React", "MongoDB"],
        "experience": [
            {"position": "Software Engineer", "company": "Tech Company",
             "description": "Developed web features that improved user engagement"}
        ]
    }
    
    # Version 3: Final polish
    v3 = {
        "name": "Developer",
        "contact": {"email": "dev@example.com", "phone": "555-0000", "location": "Remote"},
        "summary": "Full-stack engineer with 3 years building scalable web applications. Proficient in Python, JavaScript, and modern frameworks.",
        "skills": ["Python", "JavaScript", "React", "Node.js", "MongoDB", "PostgreSQL", "Docker", "AWS"],
        "experience": [
            {"position": "Software Engineer", "company": "Tech Company",
             "description": "Developed features that increased user engagement by 35%. Implemented CI/CD pipeline reducing deployment time by 60%."}
        ],
        "education": [{"degree": "BS Computer Science", "institution": "University"}]
    }
    
    agent = ResumeQualityAgent()
    
    versions = [v1, v2, v3]
    
    print(f"\nVersion Comparison:\n")
    print(f"{'Version':<15} {'Score':<10} {'Level':<12} {'Issues':<10} {'Status'}")
    print("-" * 60)
    
    for i, version in enumerate(versions, 1):
        report = agent.evaluate_resume(version)
        score = report['overall_score']
        level = report['quality_level']
        issues = len(report['critical_issues'])
        status = "✓ Ready" if score >= 80 else "⚠ Improve"
        
        print(f"Version {i:<8} {score:<10} {level:<12} {issues:<10} {status}")
    
    # Show improvement trajectory
    print(f"\nImprovement Trajectory:")
    for i, version in enumerate(versions, 1):
        report = agent.evaluate_resume(version)
        score = report['overall_score']
        bar = "█" * (score // 10)
        print(f"  V{i}: {bar} {score}/100")
    
    v1_score = agent.evaluate_resume(v1)['overall_score']
    v3_score = agent.evaluate_resume(v3)['overall_score']
    total_improvement = v3_score - v1_score
    print(f"\nTotal Improvement: +{total_improvement} points ({v1_score} → {v3_score})")
    
    return versions


def example_5_batch_quality_check():
    """Example 5: Batch check multiple resumes"""
    print("\n" + "=" * 60)
    print("EXAMPLE 5: Batch Quality Check")
    print("=" * 60)
    
    # Multiple resumes to check
    resumes = [
        {
            "id": "resume_001",
            "data": {
                "name": "Candidate A",
                "contact": {"email": "a@example.com"},
                "summary": "Developer",
                "skills": ["Python"],
                "experience": [{"position": "Dev", "company": "Corp"}]
            }
        },
        {
            "id": "resume_002",
            "data": {
                "name": "Candidate B",
                "contact": {"email": "b@example.com", "phone": "555-1111"},
                "summary": "Full-stack engineer with 5 years experience",
                "skills": ["Python", "JavaScript", "React", "MongoDB"],
                "experience": [
                    {"position": "Senior Engineer", "company": "Tech",
                     "description": "Led team achieving 40% improvement"}
                ]
            }
        },
        {
            "id": "resume_003",
            "data": {
                "name": "Candidate C",
                "contact": {"email": "c@example.com"},
                "skills": [],
                "experience": []
            }
        }
    ]
    
    agent = ResumeQualityAgent()
    
    print(f"\nBatch Processing {len(resumes)} Resumes:\n")
    
    results = []
    for resume in resumes:
        report = agent.evaluate_resume(resume['data'])
        results.append({
            "id": resume['id'],
            "score": report['overall_score'],
            "level": report['quality_level'],
            "issues": len(report['critical_issues'])
        })
    
    print(f"{'Resume':<15} {'Score':<10} {'Level':<12} {'Issues'}")
    print("-" * 50)
    
    for result in results:
        print(f"{result['id']:<15} {result['score']:<10} {result['level']:<12} {result['issues']}")
    
    avg_score = sum(r['score'] for r in results) / len(results)
    print(f"\nAverage Score: {avg_score:.0f}/100")
    
    best = max(results, key=lambda x: x['score'])
    print(f"Best Resume: {best['id']} ({best['score']}/100)")
    
    worst = min(results, key=lambda x: x['score'])
    print(f"Worst Resume: {worst['id']} ({worst['score']}/100)")
    
    return results


def example_6_pdf_quality_check():
    """Example 6: Extract and check PDF resume"""
    print("\n" + "=" * 60)
    print("EXAMPLE 6: PDF Resume Quality Check")
    print("=" * 60)
    
    # Simulate PDF extraction
    pdf_path = "shmuel_toren_resume2026.pdf"
    
    print(f"\nProcessing: {pdf_path}\n")
    
    try:
        # Extract resume from PDF
        resume = PDFResumeExtractor.extract_from_pdf(pdf_path)
        
        print(f"✓ Extracted resume from PDF")
        print(f"  Name: {resume.get('name', 'Unknown')}")
        print(f"  Email: {resume.get('contact', {}).get('email', 'N/A')}")
        print(f"  Skills: {len(resume.get('skills', []))} identified")
        
        # Check quality
        agent = ResumeQualityAgent()
        report = agent.evaluate_resume(resume)
        
        print(f"\nQuality Assessment:")
        print(f"  Overall Score: {report['overall_score']}/100")
        print(f"  Quality Level: {report['quality_level'].upper()}")
        print(f"  Critical Issues: {len(report['critical_issues'])}")
        print(f"  Suggestions: {len(report['suggestions'])}")
        
        if report['critical_issues']:
            print(f"\n  Critical Issues to Fix:")
            for issue in report['critical_issues']:
                print(f"    • {issue}")
        
        return report
        
    except FileNotFoundError:
        print(f"⚠ PDF file not found: {pdf_path}")
        print("  Run this example with an actual PDF file")
        return None


if __name__ == "__main__":
    print("\n" + "=" * 80)
    print("RESUME QUALITY CHECKER - USAGE EXAMPLES")
    print("=" * 80 + "\n")
    
    try:
        # Run examples
        example_1_basic_quality_check()
        example_2_improvement_plan()
        example_3_section_comparison()
        example_4_compare_versions()
        example_5_batch_quality_check()
        example_6_pdf_quality_check()
        
        print("\n" + "=" * 80)
        print("✓ ALL EXAMPLES COMPLETED SUCCESSFULLY")
        print("=" * 80 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error running examples: {e}")
        import traceback
        traceback.print_exc()
