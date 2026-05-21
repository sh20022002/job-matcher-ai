"""
Test suite for Template Engine and Resume Tailoring
Validates consistent formatting and placeholder injection
"""

import pytest
import json
from pathlib import Path
from backend.services.template_engine import TemplateEngine


class TestTemplateEngine:
    """Test template engine placeholder functionality"""
    
    @pytest.fixture
    def template_engine(self):
        """Initialize template engine"""
        return TemplateEngine()
    
    @pytest.fixture
    def sample_resume_data(self):
        """Sample resume data for testing"""
        return {
            "full_name": "John Smith",
            "email": "john@example.com",
            "phone": "(555) 123-4567",
            "location": "San Francisco, CA",
            "professional_summary": "Experienced software engineer with 5+ years in full-stack development",
            "skills": [
                {"skill_name": "Python"},
                {"skill_name": "JavaScript"},
                {"skill_name": "React"}
            ],
            "experience": [
                {
                    "job_title": "Senior Developer",
                    "company_name": "Tech Corp",
                    "location": "SF, CA",
                    "start_date": "2021-01",
                    "end_date": "Present",
                    "job_description": "Led development of microservices"
                }
            ],
            "education": [
                {
                    "degree": "BS Computer Science",
                    "institution": "State University",
                    "location": "Sacramento, CA",
                    "graduation_date": "2018"
                }
            ]
        }
    
    def test_simple_placeholder_replacement(self, template_engine, sample_resume_data):
        """Test basic placeholder replacement"""
        template = "Name: {{full_name}}, Email: {{email}}"
        result = template_engine._process_placeholders(template, sample_resume_data)
        
        assert "John Smith" in result
        assert "john@example.com" in result
    
    def test_conditional_section_with_data(self, template_engine, sample_resume_data):
        """Test conditional sections render when data exists"""
        template = "{{#IF_professional_summary}}Summary: {{professional_summary}}{{/IF_professional_summary}}"
        result = template_engine._process_conditionals(template, sample_resume_data)
        
        assert "Summary:" in result
        assert "Experienced software engineer" in result
    
    def test_conditional_section_without_data(self, template_engine):
        """Test conditional sections are removed when data missing"""
        data = {"full_name": "Test"}
        template = "{{#IF_professional_summary}}Summary: {{professional_summary}}{{/IF_professional_summary}}"
        result = template_engine._process_conditionals(template, data)
        
        assert "Summary:" not in result
        assert result.strip() == ""
    
    def test_loop_rendering(self, template_engine, sample_resume_data):
        """Test loop sections render for each item"""
        template = "{{#SKILLS}}[{{skill_name}}] {{/SKILLS}}"
        result = template_engine._process_loops(template, sample_resume_data)
        
        assert "[Python]" in result
        assert "[JavaScript]" in result
        assert "[React]" in result
    
    def test_full_resume_rendering(self, template_engine, sample_resume_data):
        """Test complete resume rendering with template"""
        rendered = template_engine.render(sample_resume_data)
        
        assert "John Smith" in rendered
        assert "john@example.com" in rendered
        assert "(555) 123-4567" in rendered
        assert "Python" in rendered
        assert "Senior Developer" in rendered
        assert "Tech Corp" in rendered
        assert "BS Computer Science" in rendered
        assert "<!DOCTYPE html>" in rendered
    
    def test_empty_fields_handling(self, template_engine):
        """Test that empty fields don't break rendering"""
        data = {
            "full_name": "Jane Doe",
            "email": "",
            "phone": "",
            "location": "",
            "professional_summary": "",
            "skills": [],
            "experience": [],
            "education": []
        }
        
        rendered = template_engine.render(data)
        assert "Jane Doe" in rendered
        # Should not have empty conditional sections
        assert "Professional Summary" not in rendered or "{{" not in rendered
    
    def test_format_resume_data_basic(self):
        """Test formatting resume data for template"""
        resume = {
            "name": "Alice Johnson",
            "contact": {
                "email": "alice@example.com",
                "phone": "555-9876"
            },
            "summary": "Expert in cloud architecture",
            "skills": ["AWS", "Docker", "Kubernetes"],
            "experience": [
                {
                    "position": "Cloud Architect",
                    "company": "CloudCorp",
                    "start_date": "2020-06",
                    "end_date": "2023-12",
                    "description": "Designed multi-region architecture"
                }
            ],
            "education": [],
            "projects": [],
            "certifications": []
        }
        
        formatted = TemplateEngine.format_resume_data(resume)
        
        assert formatted["full_name"] == "Alice Johnson"
        assert formatted["email"] == "alice@example.com"
        assert len(formatted["skills"]) == 3
        assert formatted["skills"][0]["skill_name"] == "AWS"
        assert len(formatted["experience"]) == 1
        assert formatted["experience"][0]["job_title"] == "Cloud Architect"
    
    def test_multiple_resumes_consistent_format(self, template_engine):
        """Test that multiple resumes render with consistent styling"""
        resumes = [
            {
                "full_name": "Resume One",
                "email": "one@example.com",
                "phone": "111-1111",
                "location": "NYC",
                "professional_summary": "Summary one",
                "skills": [{"skill_name": "Skill1"}],
                "experience": [],
                "education": []
            },
            {
                "full_name": "Resume Two",
                "email": "two@example.com",
                "phone": "222-2222",
                "location": "LA",
                "professional_summary": "Summary two",
                "skills": [{"skill_name": "Skill2"}],
                "experience": [],
                "education": []
            }
        ]
        
        rendered_1 = template_engine.render(resumes[0])
        rendered_2 = template_engine.render(resumes[1])
        
        # Both should have consistent HTML structure
        assert rendered_1.count("<div class=\"section\">") == rendered_2.count("<div class=\"section\">")
        assert rendered_1.count("<div class=\"header\">") == rendered_2.count("<div class=\"header\">")
        
        # Different content should be present
        assert "Resume One" in rendered_1
        assert "Resume Two" in rendered_2
        assert "Skill1" in rendered_1
        assert "Skill2" in rendered_2


class TestResumeTailoringConsistency:
    """Test that resume tailoring maintains consistent format across different tailors"""
    
    def test_tailored_resumes_same_structure(self):
        """Test that differently tailored resumes maintain same HTML structure"""
        template_engine = TemplateEngine()
        
        base_resume = {
            "full_name": "Test User",
            "email": "test@example.com",
            "phone": "555-0000",
            "location": "Remote",
            "professional_summary": "Full-stack developer",
            "skills": [{"skill_name": "Python"}, {"skill_name": "JavaScript"}],
            "experience": [
                {
                    "job_title": "Developer",
                    "company_name": "Company A",
                    "start_date": "2020-01",
                    "end_date": "Present",
                    "job_description": "General development work"
                }
            ],
            "education": []
        }
        
        # Tailor for first job
        tailored_1 = base_resume.copy()
        tailored_1["professional_summary"] = "Backend developer specializing in Python"
        rendered_1 = template_engine.render(tailored_1)
        
        # Tailor for second job
        tailored_2 = base_resume.copy()
        tailored_2["professional_summary"] = "Frontend developer with React expertise"
        rendered_2 = template_engine.render(tailored_2)
        
        # Both should have same CSS classes and structure
        assert rendered_1.count("<div class=\"entry-title\">") == rendered_2.count("<div class=\"entry-title\">")
        assert rendered_1.count("<div class=\"section-title\">") == rendered_2.count("<div class=\"section-title\">")
        
        # Different summaries should be visible
        assert "Backend developer specializing in Python" in rendered_1
        assert "Frontend developer with React expertise" in rendered_2
    
    def test_placeholder_injection_between_resumes(self):
        """Test that placeholders inject correctly between resume tailorings"""
        template_engine = TemplateEngine()
        
        resumes = []
        for i in range(3):
            resume = {
                "full_name": f"Candidate {i+1}",
                "email": f"candidate{i+1}@example.com",
                "phone": f"555-{i+1:04d}",
                "location": f"Location {i+1}",
                "professional_summary": f"Professional summary {i+1}",
                "skills": [{"skill_name": f"Skill{i+1}"}, {"skill_name": f"Skill{i+2}"}],
                "experience": [],
                "education": []
            }
            resumes.append(resume)
        
        rendered_list = [template_engine.render(r) for r in resumes]
        
        # Each rendered resume should have unique content
        for i, rendered in enumerate(rendered_list):
            assert f"Candidate {i+1}" in rendered
            assert f"candidate{i+1}@example.com" in rendered
            assert f"Skill{i+1}" in rendered
        
        # Verify structure is consistent
        for rendered in rendered_list:
            assert rendered.count("<div class=\"container\">") == 1
            assert "<!DOCTYPE html>" in rendered


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
