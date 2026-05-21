"""
Example usage of the Resume Tailoring System
Demonstrates how to tailor Shmuel's resume for different job opportunities
"""

from backend.services.pdf_extractor import PDFResumeExtractor
from backend.services.claude_service import ClaudeService
from backend.services.resume_tailor_engine import TailorEngine, ResumeTemplateInjector
import json
from pathlib import Path


def example_1_basic_tailoring():
    """
    Example 1: Extract Shmuel's resume and tailor for a specific job
    """
    print("=" * 60)
    print("EXAMPLE 1: Basic Resume Tailoring")
    print("=" * 60)
    
    # Step 1: Extract resume from PDF
    pdf_path = "shmuel_toren_resume2026.pdf"
    resume_content = PDFResumeExtractor.extract_from_pdf(pdf_path)
    
    print("\n1. Extracted Resume Content:")
    print(f"   Name: {resume_content.get('name', 'N/A')}")
    print(f"   Skills: {resume_content.get('skills', [])[:3]}...")
    
    # Step 2: Create tailor engine
    tailor_engine = TailorEngine()  # Can pass claude_service for AI tailoring
    
    # Step 3: Define job to tailor for
    job_description = """
    Senior Backend Developer Position
    Requirements:
    - 5+ years Python experience
    - MongoDB expertise
    - Docker and Kubernetes
    - CI/CD pipeline experience
    - Team leadership skills
    """
    
    matched_skills = ["Python", "MongoDB", "Docker", "Git"]
    
    # Step 4: Tailor resume
    result = tailor_engine.tailor_for_job(
        base_resume=resume_content,
        job_description=job_description,
        matched_skills=matched_skills
    )
    
    print("\n2. Tailoring Results:")
    print(f"   Matched Skills: {result['matched_skills']}")
    print(f"   Tailored Sections: {result['tailored_sections']}")
    
    print("\n3. Tailored Resume Preview:")
    print("-" * 60)
    print(result['rendered_text'][:500] + "...")
    print("-" * 60)
    
    return result


def example_2_multiple_job_versions():
    """
    Example 2: Generate tailored resume for multiple job opportunities
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Multiple Job Tailoring")
    print("=" * 60)
    
    # Extract base resume
    pdf_path = "shmuel_toren_resume2026.pdf"
    base_resume = PDFResumeExtractor.extract_from_pdf(pdf_path)
    
    # Define multiple job opportunities
    jobs = [
        {
            "title": "Python Backend Developer",
            "description": "Backend role focusing on Python and MongoDB",
            "matched_skills": ["Python", "MongoDB", "Docker"]
        },
        {
            "title": "JavaScript Full-Stack Developer",
            "description": "Full-stack role with React and Node.js",
            "matched_skills": ["JavaScript", "React", "Node.js"]
        },
        {
            "title": "DevOps Engineer",
            "description": "Infrastructure and deployment engineer",
            "matched_skills": ["Docker", "Git", "Linux", "CI/CD"]
        }
    ]
    
    # Create tailor engine
    tailor_engine = TailorEngine()
    
    # Generate tailored versions
    print("\nGenerating tailored resumes for multiple jobs...")
    results = tailor_engine.generate_multiple_tailored_versions(base_resume, jobs)
    
    print(f"\n✓ Generated {len(results)} tailored resume versions\n")
    
    for i, result in enumerate(results, 1):
        print(f"{i}. {result['job_title']}")
        print(f"   Matched Skills: {', '.join(result['matched_skills'])}")
        print(f"   Resume Length: {len(result['rendered_text'])} characters")
        print()
    
    return results


def example_3_with_ai_tailoring():
    """
    Example 3: Use Claude AI for intelligent tailoring
    """
    print("=" * 60)
    print("EXAMPLE 3: AI-Powered Tailoring with Claude")
    print("=" * 60)
    
    # Initialize Claude service (requires API key)
    try:
        from backend.config import get_settings
        settings = get_settings()
        claude_service = ClaudeService(settings.claude_api_key)
        
        # Extract resume
        pdf_path = "shmuel_toren_resume2026.pdf"
        base_resume = PDFResumeExtractor.extract_from_pdf(pdf_path)
        
        # Create tailor engine WITH Claude
        tailor_engine = TailorEngine(claude_service=claude_service)
        
        job_description = """
        Senior Software Engineer at Tech Company
        We're looking for someone experienced with:
        - Full-stack development (Backend + Frontend)
        - Python and JavaScript
        - MongoDB databases
        - Docker containerization
        - Agile/Scrum methodologies
        """
        
        matched_skills = ["Python", "JavaScript", "MongoDB", "Docker", "Agile"]
        
        print("\nTailoring with AI assistance...")
        result = tailor_engine.tailor_for_job(
            base_resume=base_resume,
            job_description=job_description,
            matched_skills=matched_skills
        )
        
        print("✓ AI Tailoring Complete!")
        print(f"  Matched Skills: {result['matched_skills']}")
        print("\nAI-Enhanced Resume Preview:")
        print("-" * 60)
        print(result['rendered_text'][:600] + "...")
        print("-" * 60)
        
        return result
        
    except Exception as e:
        print(f"\n⚠ Note: Claude AI tailoring requires API key: {e}")
        print("Falling back to heuristic tailoring...")
        return None


def example_4_template_customization():
    """
    Example 4: Customize template with specific placeholders
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Template Customization")
    print("=" * 60)
    
    # Extract resume
    pdf_path = "shmuel_toren_resume2026.pdf"
    base_resume = PDFResumeExtractor.extract_from_pdf(pdf_path)
    
    # Create custom tailored data
    custom_data = ResumeTemplateInjector.create_tailored_data(
        base_resume=base_resume,
        tailored_sections={
            # Override specific sections
            "objective": "Seeking a Python/MongoDB backend developer role",
            "summary": "Full-stack developer with 3+ years experience in Python, JavaScript, and cloud technologies. Passionate about building scalable systems and mentoring junior developers.",
            "programming_languages": "Python, JavaScript, Java, Bash, SQL"
        }
    )
    
    # Render with custom data
    injector = ResumeTemplateInjector()
    rendered = injector.render(custom_data)
    
    print("\n✓ Template customized successfully!")
    print("\nCustomized Resume Preview:")
    print("-" * 60)
    print(rendered[:500] + "...")
    print("-" * 60)
    
    return rendered


def example_5_batch_processing():
    """
    Example 5: Process multiple resumes and generate tailored versions
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 5: Batch Processing")
    print("=" * 60)
    
    # Simulate multiple resumes
    pdf_files = [
        "shmuel_toren_resume2026.pdf",
        # In real scenario: "other_resume.pdf", "another_resume.pdf"
    ]
    
    # Jobs to tailor for
    target_jobs = [
        {
            "title": "Backend Developer",
            "description": "Python and MongoDB role",
            "matched_skills": ["Python", "MongoDB"]
        },
        {
            "title": "Full-Stack Developer",
            "description": "React and Node.js",
            "matched_skills": ["JavaScript", "React"]
        }
    ]
    
    print(f"\nProcessing {len(pdf_files)} resume(s) for {len(target_jobs)} job(s)...")
    print(f"Total tailored versions to generate: {len(pdf_files) * len(target_jobs)}\n")
    
    all_results = {}
    
    for pdf_file in pdf_files:
        if not Path(pdf_file).exists():
            print(f"⚠ Skipping {pdf_file} (not found)")
            continue
        
        # Extract resume
        base_resume = PDFResumeExtractor.extract_from_pdf(pdf_file)
        candidate_name = base_resume.get("name", "Unknown")
        
        # Tailor for all jobs
        tailor_engine = TailorEngine()
        results = tailor_engine.generate_multiple_tailored_versions(
            base_resume, target_jobs
        )
        
        all_results[candidate_name] = results
        print(f"✓ Generated {len(results)} versions for {candidate_name}")
    
    print(f"\n✓ Batch processing complete!")
    print(f"  Total versions generated: {sum(len(v) for v in all_results.values())}")
    
    return all_results


def example_6_compare_tailoring_consistency():
    """
    Example 6: Verify that tailoring maintains consistent formatting
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 6: Tailoring Consistency Check")
    print("=" * 60)
    
    # Extract resume
    pdf_path = "shmuel_toren_resume2026.pdf"
    base_resume = PDFResumeExtractor.extract_from_pdf(pdf_path)
    
    # Create multiple tailored versions
    tailor_engine = TailorEngine()
    jobs = [
        {
            "title": "Job 1",
            "description": "First opportunity",
            "matched_skills": ["Python", "MongoDB"]
        },
        {
            "title": "Job 2",
            "description": "Second opportunity",
            "matched_skills": ["JavaScript", "React"]
        },
        {
            "title": "Job 3",
            "description": "Third opportunity",
            "matched_skills": ["Docker", "Kubernetes"]
        }
    ]
    
    results = tailor_engine.generate_multiple_tailored_versions(base_resume, jobs)
    
    # Check consistency
    print("\nVerifying format consistency across tailored resumes...\n")
    
    section_counts = {}
    for result in results:
        rendered = result['rendered_text']
        
        # Count key sections
        sections = {
            "Curriculum Vitae": rendered.count("Curriculum Vitae"),
            "Summary": rendered.count("Summary"),
            "Skills": rendered.count("Skills"),
            "Languages": rendered.count("Languages"),
            "Certifications": rendered.count("Certifications"),
            "Projects": rendered.count("Projects"),
            "Experience": rendered.count("Experience")
        }
        
        section_counts[result['job_title']] = sections
    
    # Display consistency check results
    print("Section counts by tailored resume:")
    print("-" * 60)
    
    for job_title, sections in section_counts.items():
        print(f"\n{job_title}:")
        for section, count in sections.items():
            status = "✓" if count == 1 else "✗"
            print(f"  {status} {section}: {count}")
    
    # Verify all have same structure
    all_sections_match = all(
        list(sections.values()) == list(next(iter(section_counts.values())).values())
        for sections in section_counts.values()
    )
    
    if all_sections_match:
        print("\n✓ ALL TAILORED RESUMES HAVE CONSISTENT STRUCTURE!")
    else:
        print("\n✗ Structure inconsistency detected!")
    
    return section_counts


if __name__ == "__main__":
    # Run examples
    print("\n" + "=" * 80)
    print("RESUME TAILORING SYSTEM - EXAMPLES")
    print("=" * 80 + "\n")
    
    try:
        # Example 1: Basic tailoring
        example_1_basic_tailoring()
        
        # Example 2: Multiple jobs
        example_2_multiple_job_versions()
        
        # Example 3: AI tailoring (optional)
        example_3_with_ai_tailoring()
        
        # Example 4: Template customization
        example_4_template_customization()
        
        # Example 5: Batch processing
        example_5_batch_processing()
        
        # Example 6: Consistency check
        example_6_compare_tailoring_consistency()
        
        print("\n" + "=" * 80)
        print("✓ ALL EXAMPLES COMPLETED SUCCESSFULLY")
        print("=" * 80 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error running examples: {e}")
        import traceback
        traceback.print_exc()
