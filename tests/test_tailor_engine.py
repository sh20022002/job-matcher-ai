"""
Test suite for Resume Tailor Engine
Validates consistent formatting and placeholder injection across multiple resumes
"""

import pytest
from backend.services.resume_tailor_engine import (
    ResumePlaceholders, ResumeTemplateInjector, TailorEngine
)


class TestResumeTemplateInjector:
    """Test template rendering with placeholder injection"""
    
    @pytest.fixture
    def sample_resume_data(self):
        """Sample resume data matching Shmuel's format"""
        return {
            "name": "Shmuel Toren",
            "location": "Shilo, Israel",
            "relocation_status": "Open for relocation",
            "phone": "(+972) 544-381-0045",
            "email": "shmuel.tor@gmail.com",
            "objective": "Looking to obtain software development skills and knowledge.",
            "summary": "Eager and diligent student seeking entry-level backend development role. Skilled in programming, passionate about maintainable code, and a strong team player.",
            "programming_languages": "JavaScript, Python, Java, bash",
            "web_development": "HTML5",
            "database": "MongoDB",
            "version_control": "Git, GitHub",
            "devops": "various Dev Ops Methodologies, like agile and scrum",
            "testing": "Strong debugging and testing skills",
            "tools": "Docker",
            "os": "Linux",
            "language_1": "English (Fluent) (US citizen)",
            "language_2": "Hebrew (Fluent)",
            "language_3": "Arabic (Intermediate)",
            "certifications": [
                "Scientific Computing with Python | freeCodeCamp",
                "JavaScript Algorithms and Data Structures Certification | freeCodeCamp",
                "IBM DevOps and Software Engineering",
                "Divide and Conquer, Sorting and Searching, and Randomized Algorithms"
            ],
            "projects": [
                "ECG Analyzer - uses LSTM model to find ECG signal anomalies by taking a photo of electrocardiogram result.",
                "scratch detection assignment - An elegant solution for detection of scratches on wafer 70x70 pixel maps",
                "other projects in GitHub"
            ],
            "experience": [
                "Currently obtaining bachelors in computer science at open university",
                "Military service - Combat soldier, platoon Joint Terminal Attack Controller and platoon sergeant - IDF Nahal Brigade 2020 - 2023",
                "full basic ejection 2019"
            ]
        }
    
    def test_template_renders_all_placeholders(self, sample_resume_data):
        """Test that all placeholders render with data"""
        injector = ResumeTemplateInjector()
        rendered = injector.render(sample_resume_data)
        
        assert "Shmuel Toren" in rendered
        assert "Shilo, Israel" in rendered
        assert "shmuel.tor@gmail.com" in rendered
        assert "(+972) 544-381-0045" in rendered
        assert "Python" in rendered
        assert "MongoDB" in rendered
        assert "GitHub" in rendered
    
    def test_template_handles_empty_fields(self):
        """Test that template handles missing data gracefully"""
        data = {
            "name": "Test Person",
            "location": "",
            "phone": "",
            "email": "",
            "objective": "",
            "summary": "",
            "programming_languages": "",
            "web_development": "",
            "database": "",
            "version_control": "",
            "devops": "",
            "testing": "",
            "tools": "",
            "os": "",
            "language_1": "",
            "language_2": "",
            "language_3": "",
            "certifications": "",
            "projects": "",
            "experience": ""
        }
        
        injector = ResumeTemplateInjector()
        rendered = injector.render(data)
        
        assert "Test Person" in rendered
        assert "Curriculum Vitae" in rendered
    
    def test_create_tailored_data_preserves_structure(self, sample_resume_data):
        """Test that tailored data preserves resume structure"""
        tailored_data = ResumeTemplateInjector.create_tailored_data(sample_resume_data)
        
        # Check all keys exist
        assert "name" in tailored_data
        assert "email" in tailored_data
        assert "programming_languages" in tailored_data
        assert "skills" not in tailored_data  # Should not have extra keys
        
        # Check values are strings or properly formatted
        assert isinstance(tailored_data["name"], str)
        assert isinstance(tailored_data["programming_languages"], str)


class TestTailorEngine:
    """Test tailoring engine functionality"""
    
    @pytest.fixture
    def base_resume(self):
        """Base resume for testing"""
        return {
            "name": "Test Developer",
            "location": "Remote",
            "phone": "555-0000",
            "email": "dev@example.com",
            "objective": "Seeking software development role",
            "summary": "Experienced developer with full-stack capabilities",
            "programming_languages": ["Python", "JavaScript", "Java"],
            "database": "MongoDB, PostgreSQL",
            "web_development": "React, HTML5",
            "version_control": "Git, GitHub",
            "devops": ["Docker", "Kubernetes", "CI/CD"],
            "testing": ["Jest", "PyTest"],
            "tools": "VS Code, Docker",
            "os": "Linux, Windows",
            "language_1": "English (Fluent)",
            "certifications": ["AWS Certified Developer"],
            "projects": ["Project A", "Project B"],
            "experience": ["Exp 1", "Exp 2"]
        }
    
    def test_tailor_engine_reorders_skills(self, base_resume):
        """Test that tailor engine prioritizes matched skills"""
        engine = TailorEngine()
        
        matched_skills = ["JavaScript", "React"]
        result = engine.tailor_for_job(
            base_resume=base_resume,
            job_description="Need someone good with React and JavaScript",
            matched_skills=matched_skills
        )
        
        rendered = result["rendered_text"]
        
        # Should contain the skills
        assert "JavaScript" in rendered
        assert "React" in rendered
    
    def test_multiple_tailored_versions_consistency(self, base_resume):
        """Test that multiple tailored versions maintain consistent structure"""
        engine = TailorEngine()
        
        jobs = [
            {
                "title": "Backend Developer",
                "description": "Need Python and MongoDB expertise",
                "matched_skills": ["Python", "MongoDB"]
            },
            {
                "title": "Frontend Developer",
                "description": "React and JavaScript specialist needed",
                "matched_skills": ["JavaScript", "React"]
            },
            {
                "title": "Full-Stack Developer",
                "description": "Need both backend and frontend skills",
                "matched_skills": ["Python", "JavaScript", "React"]
            }
        ]
        
        results = engine.generate_multiple_tailored_versions(base_resume, jobs)
        
        assert len(results) == 3
        
        # Check that all have consistent keys
        for result in results:
            assert "tailored_data" in result
            assert "rendered_text" in result
            assert "matched_skills" in result
            assert "job_title" in result
        
        # Check that all have same basic structure in rendered text
        for result in results:
            rendered = result["rendered_text"]
            assert "Curriculum Vitae" in rendered
            assert "Summary" in rendered
            assert "Skills" in rendered
    
    def test_tailor_engine_injection_between_jobs(self, base_resume):
        """Test that injected content changes between different job tailors"""
        engine = TailorEngine()
        
        # Tailor for Python job
        result_python = engine.tailor_for_job(
            base_resume=base_resume,
            job_description="Need experienced Python developer",
            matched_skills=["Python", "Docker"]
        )
        
        # Tailor for JavaScript job
        result_js = engine.tailor_for_job(
            base_resume=base_resume,
            job_description="Need experienced JavaScript developer",
            matched_skills=["JavaScript", "React"]
        )
        
        # Both should have different matched skills
        assert result_python["matched_skills"] != result_js["matched_skills"]
        
        # Base structure should be same
        assert result_python["rendered_text"].count("Curriculum Vitae") == \
               result_js["rendered_text"].count("Curriculum Vitae")


class TestPlaceholderInjection:
    """Test placeholder system for consistent resume injection"""
    
    def test_placeholders_are_defined(self):
        """Test that all placeholder constants are defined"""
        placeholders = [
            ResumePlaceholders.LOCATION,
            ResumePlaceholders.PHONE,
            ResumePlaceholders.EMAIL,
            ResumePlaceholders.NAME,
            ResumePlaceholders.SUMMARY,
            ResumePlaceholders.PROGRAMMING_LANGUAGES,
            ResumePlaceholders.PROJECTS,
            ResumePlaceholders.EXPERIENCE
        ]
        
        for placeholder in placeholders:
            assert isinstance(placeholder, str)
            assert "{{" in placeholder and "}}" in placeholder
    
    def test_format_skills_handles_various_inputs(self):
        """Test skill formatting with different input types"""
        # List of strings
        result1 = ResumeTemplateInjector._format_skills(["Python", "Java", "C++"])
        assert "Python" in result1
        assert "Java" in result1
        
        # Single string (already formatted)
        result2 = ResumeTemplateInjector._format_skills("Python, Java")
        assert result2 == "Python, Java"
        
        # Empty list
        result3 = ResumeTemplateInjector._format_skills([])
        assert result3 == ""
    
    def test_format_list_creates_proper_bullet_points(self):
        """Test list formatting with proper bullet points"""
        items = ["Item 1", "Item 2", "Item 3"]
        result = ResumeTemplateInjector._format_list(items)
        
        assert "- Item 1" in result
        assert "- Item 2" in result
        assert "- Item 3" in result
        assert result.count("\n") >= 2  # At least 2 newlines for 3 items


class TestConsistentFormatAcrossResumes:
    """Ensure consistent formatting across multiple resume tailorings"""
    
    def test_resume_structure_consistency(self):
        """Test that multiple tailored resumes have identical structure"""
        injector = ResumeTemplateInjector()
        
        resumes = [
            {
                "name": f"Developer {i}",
                "location": "City",
                "phone": "555-0000",
                "email": f"dev{i}@example.com",
                "objective": "Seeking role",
                "summary": "Summary text",
                "programming_languages": "Python, JavaScript",
                "web_development": "React",
                "database": "MongoDB",
                "version_control": "Git",
                "devops": "",
                "testing": "",
                "tools": "Docker",
                "os": "Linux",
                "language_1": "English",
                "language_2": "",
                "language_3": "",
                "certifications": "",
                "projects": "",
                "experience": ""
            }
            for i in range(3)
        ]
        
        rendered_list = [injector.render(r) for r in resumes]
        
        # All should have same number of major sections
        for rendered in rendered_list:
            assert rendered.count("Curriculum Vitae") == 1
            assert rendered.count("Summary") == 1
            assert rendered.count("Skills") == 1
            assert rendered.count("Languages") == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
