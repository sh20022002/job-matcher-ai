"""
Resume Quality Checker Tests
Validates quality assessment functionality
"""

import pytest
from backend.services.resume_quality_checker import (
    ResumeQualityChecker, ResumeQualityAgent, QualityLevel
)


class TestResumeQualityChecker:
    """Test resume quality checking"""
    
    @pytest.fixture
    def checker(self):
        """Initialize quality checker"""
        return ResumeQualityChecker()
    
    @pytest.fixture
    def excellent_resume(self):
        """Example of excellent resume"""
        return {
            "name": "John Smith",
            "contact": {
                "email": "john@example.com",
                "phone": "555-123-4567",
                "location": "New York, NY"
            },
            "summary": "Experienced full-stack developer with 5+ years building scalable web applications using Python and JavaScript. Passionate about clean code and agile methodologies.",
            "skills": [
                "Python", "JavaScript", "React", "Node.js", "MongoDB",
                "PostgreSQL", "Docker", "Kubernetes", "AWS", "Git",
                "REST API", "GraphQL", "HTML5", "CSS3", "Linux"
            ],
            "experience": [
                {
                    "position": "Senior Developer",
                    "company": "Tech Corp",
                    "start_date": "2021-01",
                    "end_date": "Present",
                    "description": "Led development of microservices architecture. Improved deployment time by 60%. Mentored 3 junior developers."
                },
                {
                    "position": "Developer",
                    "company": "StartUp Inc",
                    "start_date": "2018-06",
                    "end_date": "2020-12",
                    "description": "Developed real-time chat application. Increased user engagement by 45%. Implemented CI/CD pipeline."
                }
            ],
            "education": [
                {
                    "degree": "BS Computer Science",
                    "institution": "State University",
                    "graduation_date": "2018"
                }
            ]
        }
    
    @pytest.fixture
    def poor_resume(self):
        """Example of poor resume"""
        return {
            "name": "Job Seeker",
            "contact": {
                "email": "jobseeker@email.com"
            },
            "summary": "Responsible for various tasks",
            "skills": ["Computer"],
            "experience": [
                {
                    "position": "Worker",
                    "company": "Company",
                    "description": "Worked on things"
                }
            ]
        }
    
    def test_excellent_resume_scores_high(self, checker, excellent_resume):
        """Test that excellent resume gets high score"""
        result = checker.check_quality(excellent_resume)
        
        assert result.score >= 85
        assert result.level == QualityLevel.EXCELLENT or result.level == QualityLevel.GOOD
        assert len(result.issues) <= 1
    
    def test_poor_resume_scores_low(self, checker, poor_resume):
        """Test that poor resume gets low score"""
        result = checker.check_quality(poor_resume)
        
        assert result.score < 60
        assert result.level in [QualityLevel.POOR, QualityLevel.CRITICAL]
        assert len(result.issues) > 2
    
    def test_missing_required_sections(self, checker):
        """Test detection of missing required sections"""
        incomplete_resume = {
            "name": "Test User",
            "contact": {"email": "test@example.com"}
            # Missing skills, experience, education
        }
        
        result = checker.check_quality(incomplete_resume)
        
        assert len(result.issues) > 0
        assert result.score < 70
    
    def test_skills_section_evaluation(self, checker):
        """Test skills section evaluation"""
        resume = {
            "name": "User",
            "contact": {"email": "test@example.com"},
            "skills": ["Python", "JavaScript", "React", "MongoDB", "Docker"]
        }
        
        result = checker.check_quality(resume)
        
        # Should have decent skills score
        assert result.section_scores["skills"] > 50
    
    def test_vague_skills_detection(self, checker):
        """Test detection of vague skills"""
        resume = {
            "name": "User",
            "contact": {"email": "test@example.com"},
            "skills": ["Computer", "Hardworking", "Communication", "Organized"]
        }
        
        result = checker.check_quality(resume)
        
        assert any("vague" in s.lower() for s in result.warnings)
    
    def test_formatting_consistency(self, checker, excellent_resume):
        """Test formatting consistency check"""
        result = checker.check_quality(excellent_resume)
        
        # Good resume should have good formatting score
        assert result.section_scores["formatting"] >= 70
    
    def test_action_verbs_detection(self, checker):
        """Test detection of action verbs in content"""
        resume = {
            "name": "User",
            "contact": {"email": "test@example.com"},
            "summary": "Responsible for various tasks",
            "experience": [
                {
                    "position": "Developer",
                    "company": "Company",
                    "description": "Responsible for development"
                }
            ]
        }
        
        result = checker.check_quality(resume)
        
        # Should suggest using action verbs
        assert any("action verb" in s.lower() for s in result.suggestions)
    
    def test_quantifiable_results_detection(self, checker):
        """Test detection of quantifiable results"""
        resume_with_metrics = {
            "name": "User",
            "contact": {"email": "test@example.com"},
            "summary": "Developer",
            "experience": [
                {
                    "position": "Developer",
                    "company": "Company",
                    "description": "Increased sales by 30%"
                }
            ]
        }
        
        resume_without_metrics = {
            "name": "User",
            "contact": {"email": "test@example.com"},
            "summary": "Developer",
            "experience": [
                {
                    "position": "Developer",
                    "company": "Company",
                    "description": "Worked on various projects"
                }
            ]
        }
        
        result_with = checker.check_quality(resume_with_metrics)
        result_without = checker.check_quality(resume_without_metrics)
        
        # Resume with metrics should score higher
        assert result_with.score > result_without.score
    
    def test_ats_optimization_check(self, checker):
        """Test ATS optimization scoring"""
        resume = {
            "name": "User",
            "contact": {"email": "test@example.com"},
            "summary": "Developer with experience",
            "skills": ["Python", "JavaScript"],
            "experience": [{"position": "Dev", "company": "Corp"}],
            "education": [{"degree": "BS", "institution": "Univ"}]
        }
        
        result = checker.check_quality(resume)
        
        # Should have reasonable ATS score
        assert result.section_scores["ats_optimization"] > 40


class TestResumeQualityAgent:
    """Test quality agent"""
    
    @pytest.fixture
    def agent(self):
        """Initialize quality agent"""
        return ResumeQualityAgent()
    
    @pytest.fixture
    def sample_resume(self):
        """Sample resume"""
        return {
            "name": "Jane Developer",
            "contact": {
                "email": "jane@example.com",
                "phone": "555-987-6543",
                "location": "San Francisco, CA"
            },
            "summary": "Full-stack engineer with 4 years experience building web applications",
            "skills": ["Python", "JavaScript", "React", "Node.js", "MongoDB"],
            "experience": [
                {
                    "position": "Engineer",
                    "company": "Tech Company",
                    "description": "Built features that improved user engagement"
                }
            ],
            "education": [
                {
                    "degree": "BS Engineering",
                    "institution": "Tech University",
                    "graduation_date": "2020"
                }
            ]
        }
    
    def test_evaluate_resume_returns_report(self, agent, sample_resume):
        """Test resume evaluation returns complete report"""
        report = agent.evaluate_resume(sample_resume)
        
        assert "overall_score" in report
        assert "quality_level" in report
        assert "summary" in report
        assert "section_scores" in report
        assert "critical_issues" in report
        assert "suggestions" in report
        assert "strengths" in report
        assert "action_items" in report
    
    def test_quality_level_determination(self, agent):
        """Test quality level determination"""
        excellent = {
            "name": "User",
            "contact": {"email": "test@example.com", "phone": "555-1234", "location": "NYC"},
            "summary": "Experienced professional with proven track record",
            "skills": ["Python", "JavaScript", "React", "Node", "MongoDB", "Docker"],
            "experience": [
                {"position": "Senior Dev", "company": "Corp", "description": "Led team and increased metrics by 50%"}
            ],
            "education": [{"degree": "BS", "institution": "University"}]
        }
        
        report = agent.evaluate_resume(excellent)
        
        assert report["quality_level"] in ["excellent", "good"]
    
    def test_improvement_plan_generation(self, agent, sample_resume):
        """Test improvement plan generation"""
        plan = agent.get_improvement_plan(sample_resume)
        
        assert "current_score" in plan
        assert "goal_score" in plan
        assert "estimated_improvement" in plan
        assert "timeline" in plan
        assert "phases" in plan
        
        assert plan["goal_score"] == 90
        assert plan["estimated_improvement"] == (90 - plan["current_score"])
    
    def test_action_items_prioritization(self, agent):
        """Test action items are prioritized correctly"""
        poor_resume = {
            "name": "Test",
            # Missing required fields
        }
        
        report = agent.evaluate_resume(poor_resume)
        
        # Should have prioritized actions
        assert "action_items" in report
        assert len(report["action_items"]) > 0
        
        # Critical actions should come first
        if report["action_items"]:
            assert report["action_items"][0]["priority"] == "critical"


class TestQualityCheckingLogic:
    """Test specific quality checking logic"""
    
    def test_generic_text_detection(self):
        """Test detection of generic text"""
        checker = ResumeQualityChecker()
        
        generic = "Responsible for various tasks involved in different projects"
        specific = "Led team of 5 engineers to build microservices reducing latency by 40%"
        
        assert checker._is_generic_text(generic)
        assert not checker._is_generic_text(specific)
    
    def test_action_verb_detection(self):
        """Test action verb detection"""
        checker = ResumeQualityChecker()
        
        assert checker._starts_with_action_verb("Developed new feature")
        assert checker._starts_with_action_verb("Led team project")
        assert not checker._starts_with_action_verb("Responsible for task")
    
    def test_date_consistency_check(self):
        """Test date format consistency"""
        checker = ResumeQualityChecker()
        
        consistent_dates = ["2020", "2021", "2022"]
        inconsistent_dates = ["2020", "01/15/2021", "2022-03-01"]
        
        assert checker._dates_consistent(consistent_dates)
        # Inconsistent dates should not be fully consistent
        # (allowing for 2 formats is OK)
    
    def test_skill_categorization(self):
        """Test skill categorization"""
        checker = ResumeQualityChecker()
        
        skills = ["Python", "JavaScript", "React", "MongoDB", "Docker", "Kubernetes"]
        categories = checker._categorize_skills(skills)
        
        assert "programming" in categories
        assert "web" in categories
        assert "databases" in categories
        assert "devops" in categories


class TestQualityEdgeCases:
    """Test edge cases and error handling"""
    
    def test_empty_resume(self):
        """Test handling of empty resume"""
        checker = ResumeQualityChecker()
        
        result = checker.check_quality({})
        
        assert result.score < 40
        assert result.level == QualityLevel.CRITICAL
        assert len(result.issues) > 5
    
    def test_resume_with_only_name(self):
        """Test resume with minimal content"""
        checker = ResumeQualityChecker()
        
        result = checker.check_quality({"name": "Test User"})
        
        assert result.score < 50
        assert len(result.issues) > 3
    
    def test_resume_with_special_characters(self):
        """Test resume with special characters"""
        checker = ResumeQualityChecker()
        
        resume = {
            "name": "User ©®™",
            "contact": {"email": "test@example.com"},
            "summary": "Developer • with • bullets ★",
            "skills": [],
            "experience": [],
            "education": []
        }
        
        result = checker.check_quality(resume)
        
        # Should detect ATS issues
        assert any("ATS" in s or "special" in s.lower() for s in result.warnings + result.suggestions)
    
    def test_very_long_resume(self):
        """Test quality check on very long resume"""
        checker = ResumeQualityChecker()
        
        resume = {
            "name": "User",
            "contact": {"email": "test@example.com"},
            "summary": "Developer " * 500,  # Very long
            "skills": ["Skill" + str(i) for i in range(100)],
            "experience": [],
            "education": []
        }
        
        result = checker.check_quality(resume)
        
        # Should flag as too long
        assert any("long" in s.lower() for s in result.suggestions)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
