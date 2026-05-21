"""
Resume Quality Checker Agent
Analyzes resume quality, completeness, and provides improvement suggestions
"""

import re
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum


class QualityLevel(Enum):
    """Resume quality rating levels"""
    EXCELLENT = "excellent"  # 90-100
    GOOD = "good"  # 75-89
    FAIR = "fair"  # 60-74
    POOR = "poor"  # 40-59
    CRITICAL = "critical"  # 0-39


@dataclass
class QualityCheckResult:
    """Result of a quality check"""
    score: int  # 0-100
    level: QualityLevel
    issues: List[str]  # Critical issues
    warnings: List[str]  # Non-critical issues
    suggestions: List[str]  # Improvement suggestions
    strengths: List[str]  # What's good about the resume
    section_scores: Dict[str, int]  # Score per section


class ResumeQualityChecker:
    """
    Quality checker agent for resumes.
    Analyzes completeness, formatting, content quality, and ATS optimization.
    """
    
    # Quality thresholds
    MIN_WORDS_SUMMARY = 20
    MAX_WORDS_SUMMARY = 100
    MIN_WORDS_DESCRIPTION = 10
    MAX_WORDS_PER_LINE = 100
    MIN_EXPERIENCE_ENTRIES = 1
    MIN_EDUCATION_ENTRIES = 1
    MIN_SKILLS_COUNT = 5
    
    # Section weights for overall score
    SECTION_WEIGHTS = {
        "completeness": 0.20,
        "formatting": 0.15,
        "content": 0.35,
        "skills": 0.15,
        "experience": 0.10,
        "ats_optimization": 0.05
    }
    
    def __init__(self, claude_service=None):
        """Initialize quality checker with optional Claude service"""
        self.claude_service = claude_service
    
    def check_quality(self, resume_content: Dict) -> QualityCheckResult:
        """
        Perform comprehensive quality check on resume
        
        Args:
            resume_content: Parsed resume dictionary
            
        Returns:
            QualityCheckResult with scores, issues, and suggestions
        """
        section_scores = {
            "completeness": self._check_completeness(resume_content),
            "formatting": self._check_formatting(resume_content),
            "content": self._check_content_quality(resume_content),
            "skills": self._check_skills(resume_content),
            "experience": self._check_experience(resume_content),
            "ats_optimization": self._check_ats_optimization(resume_content)
        }
        
        # Calculate weighted overall score
        overall_score = self._calculate_overall_score(section_scores)
        
        # Gather all issues, warnings, and suggestions
        issues = self._gather_issues(resume_content)
        warnings = self._gather_warnings(resume_content)
        suggestions = self._gather_suggestions(resume_content, section_scores)
        strengths = self._identify_strengths(resume_content, section_scores)
        
        quality_level = self._get_quality_level(overall_score)
        
        return QualityCheckResult(
            score=overall_score,
            level=quality_level,
            issues=issues,
            warnings=warnings,
            suggestions=suggestions,
            strengths=strengths,
            section_scores=section_scores
        )
    
    def _check_completeness(self, resume: Dict) -> int:
        """Check if all required sections are present and filled"""
        score = 100
        required_fields = [
            ("name", "Contact information (name)"),
            ("contact", "Contact details"),
            ("summary", "Professional summary"),
            ("skills", "Skills section"),
            ("experience", "Work experience"),
            ("education", "Education section")
        ]
        
        for field, label in required_fields:
            if field not in resume or not resume[field]:
                score -= 20
        
        # Check contact details completeness
        if "contact" in resume:
            contact = resume["contact"]
            if not contact.get("email"):
                score -= 10
            if not contact.get("phone"):
                score -= 10
            if not contact.get("location"):
                score -= 5
        
        return max(0, score)
    
    def _check_formatting(self, resume: Dict) -> int:
        """Check formatting consistency and readability"""
        score = 100
        
        # Check name length
        name = resume.get("name", "")
        if len(name) > 50 or len(name) < 2:
            score -= 10
        
        # Check for consistent date formats
        dates = self._extract_all_dates(resume)
        if dates and not self._dates_consistent(dates):
            score -= 15
        
        # Check for proper capitalization
        if name and not name[0].isupper():
            score -= 5
        
        # Check summary length
        summary = resume.get("summary", "")
        words = len(summary.split())
        if words < self.MIN_WORDS_SUMMARY:
            score -= 20
        elif words > self.MAX_WORDS_SUMMARY * 2:
            score -= 10
        
        # Check for bullet points in descriptions
        experience = resume.get("experience", [])
        if experience and isinstance(experience, list):
            for exp in experience:
                if isinstance(exp, dict):
                    desc = exp.get("description", "")
                    if desc and len(desc) > 100 and "\n" not in desc and "-" not in desc:
                        score -= 5
                        break
        
        return max(0, score)
    
    def _check_content_quality(self, resume: Dict) -> int:
        """Check quality of resume content"""
        score = 100
        
        # Check summary quality
        summary = resume.get("summary", "")
        if summary:
            words = len(summary.split())
            if self._is_generic_text(summary):
                score -= 30
            if words < self.MIN_WORDS_SUMMARY:
                score -= 15
            if self._has_spelling_errors(summary):
                score -= 15
            if not self._is_action_oriented(summary):
                score -= 10
        else:
            score -= 40
        
        # Penalize low experience/content if resume is sparse
        if not resume.get("experience"):
            score -= 20
        
        # Check for weak language
        all_text = self._extract_all_text(resume)
        weak_words = self._find_weak_words(all_text)
        if weak_words:
            score -= min(10, len(weak_words) * 2)
        
        # Check for repetitive content
        if self._has_repetitive_content(resume):
            score -= 10
        
        # Check for typos in key fields
        typo_count = self._count_typos(resume)
        score -= min(15, typo_count * 3)
        
        return max(0, score)
    
    def _check_skills(self, resume: Dict) -> int:
        """Check skills section quality"""
        score = 100
        
        skills = resume.get("skills", [])
        if not skills:
            return 20
        
        skill_count = len(skills) if isinstance(skills, list) else 1
        
        # Check skill count
        if skill_count < self.MIN_SKILLS_COUNT:
            score -= 30
        elif skill_count > 50:
            score -= 15
        
        # Check skill relevance
        if not self._skills_are_relevant(skills):
            score -= 20
        
        # Check for vague skills
        if self._has_vague_skills(skills):
            score -= 15
        
        # Check skill diversity
        if skill_count >= self.MIN_SKILLS_COUNT:
            categories = self._categorize_skills(skills)
            if len(categories) < 3:
                score -= 10
        
        return max(0, score)
    
    def _check_experience(self, resume: Dict) -> int:
        """Check work experience quality"""
        score = 100
        
        experience = resume.get("experience", [])
        if not experience:
            return 20
        
        exp_count = len(experience) if isinstance(experience, list) else 1
        
        # Check experience count
        if exp_count < self.MIN_EXPERIENCE_ENTRIES:
            score -= 30
        
        # Check description quality
        if isinstance(experience, list):
            for exp in experience:
                if isinstance(exp, dict):
                    desc = exp.get("description", "")
                    if desc:
                        words = len(desc.split())
                        if words < self.MIN_WORDS_DESCRIPTION:
                            score -= 10
                        if not self._starts_with_action_verb(desc):
                            score -= 5
        
        # Check for quantifiable results
        if not self._has_quantifiable_results(experience):
            score -= 15
        
        return max(0, score)
    
    def _check_ats_optimization(self, resume: Dict) -> int:
        """Check ATS (Applicant Tracking System) optimization"""
        score = 100
        
        # Check for problematic characters
        all_text = self._extract_all_text(resume)
        if self._has_ats_unfriendly_chars(all_text):
            score -= 20
        
        # Check keyword usage
        if not self._has_sufficient_keywords(resume):
            score -= 15
        
        # Check for proper section headers
        expected_headers = ["Summary", "Skills", "Experience", "Education"]
        found_headers = self._find_section_headers(all_text)
        if len(found_headers) < 2:
            score -= 20
        
        # Check for tables/complex formatting
        if self._has_complex_formatting(resume):
            score -= 15
        
        # Check for contact info in header
        name = resume.get("name", "")
        email = resume.get("contact", {}).get("email", "")
        if name and email and resume.get("contact", {}).get("phone") and resume.get("contact", {}).get("location"):
            score = min(100, score + 5)  # Small bonus for complete header
        
        return max(0, score)
    
    def _calculate_overall_score(self, section_scores: Dict[str, int]) -> int:
        """Calculate weighted overall score"""
        total = 0
        for section, weight in self.SECTION_WEIGHTS.items():
            section_score = section_scores.get(section, 0)
            total += section_score * weight
        
        return round(total)
    
    def _get_quality_level(self, score: int) -> QualityLevel:
        """Determine quality level from score"""
        if score >= 90:
            return QualityLevel.EXCELLENT
        elif score >= 75:
            return QualityLevel.GOOD
        elif score >= 60:
            return QualityLevel.FAIR
        elif score >= 40:
            return QualityLevel.POOR
        else:
            return QualityLevel.CRITICAL
    
    def _gather_issues(self, resume: Dict) -> List[str]:
        """Gather critical issues that must be fixed"""
        issues = []
        
        # Missing required fields
        if not resume.get("name"):
            issues.append("Missing name/header")
        
        if not resume.get("contact", {}).get("email"):
            issues.append("Missing email address")
        if not resume.get("contact", {}).get("phone"):
            issues.append("Missing phone number")
        if not resume.get("contact", {}).get("location"):
            issues.append("Missing location")
        
        if not resume.get("summary"):
            issues.append("Missing professional summary")
        
        if not resume.get("skills"):
            issues.append("Missing skills section")
        elif self._has_vague_skills(resume.get("skills", [])):
            issues.append("Vague skills detected")
        
        if not resume.get("experience"):
            issues.append("Missing work experience section")
        
        if not resume.get("education"):
            issues.append("Missing education section")
        
        # Check for typos
        all_text = self._extract_all_text(resume)
        if self._count_typos(resume) > 3:
            issues.append("Multiple spelling/grammar errors detected")
        
        return issues
    
    def _gather_warnings(self, resume: Dict) -> List[str]:
        """Gather non-critical warnings"""
        warnings = []
        
        summary = resume.get("summary", "")
        if summary:
            words = len(summary.split())
            if words < self.MIN_WORDS_SUMMARY:
                warnings.append(f"Summary is too short ({words} words, should be {self.MIN_WORDS_SUMMARY}+)")
            elif words > self.MAX_WORDS_SUMMARY * 2:
                warnings.append(f"Summary is too long ({words} words, should be {self.MAX_WORDS_SUMMARY} max)")
        
        skills = resume.get("skills", [])
        if isinstance(skills, list) and len(skills) < self.MIN_SKILLS_COUNT:
            warnings.append(f"Skills list too short (have {len(skills)}, should have {self.MIN_SKILLS_COUNT}+)")
        
        experience = resume.get("experience", [])
        if isinstance(experience, list):
            for exp in experience:
                if isinstance(exp, dict):
                    if not exp.get("description"):
                        warnings.append("Some experience entries lack descriptions")
                        break
        
        if isinstance(skills, list) and self._has_vague_skills(skills):
            warnings.append("Some skills are vague or non-specific")
        
        return warnings
    
    def _gather_suggestions(self, resume: Dict, section_scores: Dict[str, int]) -> List[str]:
        """Gather improvement suggestions"""
        suggestions = []
        
        # Content suggestions
        summary = resume.get("summary", "")
        if summary and self._is_generic_text(summary):
            suggestions.append("Make professional summary more specific to your target role")
        
        if not self._is_action_oriented(summary):
            suggestions.append("Start sentences in summary with action verbs (Developed, Led, Managed, etc.)")
        
        # Skills suggestions
        skills = resume.get("skills", [])
        if self._has_vague_skills(skills):
            suggestions.append("Replace vague skills (e.g., 'Computer' → 'Python', 'Communication' → 'Client Presentations')")
        
        # Experience suggestions
        experience = resume.get("experience", [])
        if not self._has_quantifiable_results(experience):
            suggestions.append("Add quantifiable metrics to experience descriptions (e.g., 'Increased sales by 30%')")
        
        # Format suggestions
        if not self._dates_consistent(self._extract_all_dates(resume)):
            suggestions.append("Ensure consistent date formatting throughout resume")
        
        # ATS suggestions
        all_text = self._extract_all_text(resume)
        if self._has_ats_unfriendly_chars(all_text):
            suggestions.append("Remove special characters/symbols that may not parse in ATS systems")
        
        # Length suggestions
        if len(all_text) < 500:
            suggestions.append("Resume seems short - consider adding more detail to experience and achievements")
        elif len(all_text) > 4000:
            suggestions.append("Resume is long - consider condensing or removing less relevant information")
        
        return suggestions
    
    def _identify_strengths(self, resume: Dict, section_scores: Dict[str, int]) -> List[str]:
        """Identify what's good about the resume"""
        strengths = []
        
        # Check for strong sections
        for section, score in section_scores.items():
            if score >= 90:
                strengths.append(f"Excellent {section}")
            elif score >= 80:
                strengths.append(f"Strong {section}")
        
        # Check for good content
        summary = resume.get("summary", "")
        if summary and not self._is_generic_text(summary):
            strengths.append("Professional, specific professional summary")
        
        skills = resume.get("skills", [])
        if isinstance(skills, list) and len(skills) >= 15:
            strengths.append("Comprehensive skills list")
        
        experience = resume.get("experience", [])
        if isinstance(experience, list) and len(experience) >= 3:
            strengths.append("Solid work experience history")
        
        contact = resume.get("contact", {})
        if contact.get("email") and contact.get("phone") and contact.get("location"):
            strengths.append("Complete contact information")
        
        return strengths
    
    # Helper methods
    
    @staticmethod
    def _extract_all_text(resume: Dict) -> str:
        """Extract all text from resume"""
        text_parts = []
        
        for key, value in resume.items():
            if isinstance(value, str):
                text_parts.append(value)
            elif isinstance(value, list):
                for item in value:
                    if isinstance(item, str):
                        text_parts.append(item)
                    elif isinstance(item, dict):
                        text_parts.extend(ResumeQualityChecker._extract_all_text(item).split())
            elif isinstance(value, dict):
                text_parts.append(ResumeQualityChecker._extract_all_text(value))
        
        return " ".join(text_parts)
    
    @staticmethod
    def _extract_all_dates(resume: Dict) -> List[str]:
        """Extract all dates from resume"""
        date_pattern = r'\b(\d{4}|\d{1,2}/\d{1,2}/\d{4}|\d{1,2}-\d{1,2}/\d{4})\b'
        text = ResumeQualityChecker._extract_all_text(resume)
        return re.findall(date_pattern, text)
    
    @staticmethod
    def _dates_consistent(dates: List[str]) -> bool:
        """Check if dates use consistent format"""
        if not dates:
            return True
        
        formats = set()
        for date in dates:
            if re.match(r'^\d{4}$', date):
                formats.add('year')
            elif re.match(r'^\d{1,2}/\d{1,2}/\d{4}$', date):
                formats.add('slash')
            elif re.match(r'^\d{1,2}-\d{1,2}$', date):
                formats.add('dash')
        
        return len(formats) <= 2
    
    @staticmethod
    def _is_generic_text(text: str) -> bool:
        """Check if text is too generic"""
        generic_phrases = [
            "responsible for",
            "worked on",
            "involved in",
            "various tasks",
            "different projects"
        ]
        
        text_lower = text.lower()
        return sum(1 for phrase in generic_phrases if phrase in text_lower) > 1
    
    @staticmethod
    def _is_action_oriented(text: str) -> bool:
        """Check if text uses action verbs"""
        action_verbs = [
            "achieved", "built", "created", "designed", "developed",
            "directed", "established", "expanded", "improved", "increased",
            "led", "managed", "organized", "transformed", "upgraded"
        ]
        
        text_lower = text.lower()
        return any(verb in text_lower for verb in action_verbs)
    
    @staticmethod
    def _starts_with_action_verb(text: str) -> bool:
        """Check if text starts with action verb"""
        action_verbs = [
            "achieved", "built", "created", "designed", "developed",
            "directed", "established", "expanded", "improved", "increased",
            "led", "managed", "organized", "transformed", "upgraded"
        ]
        
        first_word = text.split()[0].lower() if text.split() else ""
        return first_word in action_verbs
    
    @staticmethod
    def _has_spelling_errors(text: str) -> bool:
        """Simple check for common spelling errors"""
        common_errors = {
            "teh": "the",
            "recieve": "receive",
            "occured": "occurred",
            "seperate": "separate",
            "definately": "definitely"
        }
        
        text_lower = text.lower()
        return any(error in text_lower for error in common_errors.keys())
    
    @staticmethod
    def _count_typos(resume: Dict) -> int:
        """Count potential typos"""
        text = ResumeQualityChecker._extract_all_text(resume)
        common_errors = {
            "teh": "the", "recieve": "receive", "occured": "occurred",
            "seperate": "separate", "definately": "definitely",
            "untill": "until", "wich": "which"
        }
        
        count = 0
        text_lower = text.lower()
        for error in common_errors.keys():
            count += text_lower.count(error)
        
        return count
    
    @staticmethod
    def _find_weak_words(text: str) -> List[str]:
        """Find weak/overused words"""
        weak_words = ["very", "really", "quite", "somewhat", "pretty"]
        found = []
        
        text_lower = text.lower()
        for word in weak_words:
            if text_lower.count(f" {word} ") > 2:
                found.append(word)
        
        return found
    
    @staticmethod
    def _has_repetitive_content(resume: Dict) -> bool:
        """Check for repetitive content"""
        text = ResumeQualityChecker._extract_all_text(resume)
        sentences = text.split('.')
        
        if len(sentences) < 5:
            return False
        
        # Check for duplicate sentences
        seen = set()
        for sentence in sentences:
            clean = sentence.strip().lower()
            if clean in seen:
                return True
            seen.add(clean)
        
        return False
    
    @staticmethod
    def _skills_are_relevant(skills: List) -> bool:
        """Check if skills are relevant and professional"""
        if not skills or not isinstance(skills, list):
            return False
        
        irrelevant = ["sleeping", "breathing", "thinking", "walking"]
        skills_lower = [str(s).lower() for s in skills]
        
        return not any(irr in skills_lower for irr in irrelevant)
    
    @staticmethod
    def _has_vague_skills(skills: List) -> bool:
        """Check for vague/generic skills"""
        vague = ["computer", "software", "hardworking", "organized",
                 "responsible", "communication", "teamwork"]
        
        skills_lower = [str(s).lower() for s in skills]
        vague_count = sum(1 for s in skills_lower if any(v in s for v in vague))
        
        return vague_count > len(skills) * 0.25  # More than 25% vague
    
    @staticmethod
    def _categorize_skills(skills: List) -> List[str]:
        """Categorize skills into types"""
        categories = set()
        
        programming_langs = ["python", "javascript", "java", "c++", "go", "rust"]
        web = ["react", "angular", "vue", "html", "css", "node"]
        databases = ["sql", "mongodb", "postgresql", "mysql", "nosql"]
        devops = ["docker", "kubernetes", "jenkins", "aws", "azure"]
        
        skills_str = " ".join(str(s).lower() for s in skills)
        
        if any(lang in skills_str for lang in programming_langs):
            categories.add("programming")
        if any(w in skills_str for w in web):
            categories.add("web")
        if any(db in skills_str for db in databases):
            categories.add("databases")
        if any(d in skills_str for d in devops):
            categories.add("devops")
        
        return list(categories)
    
    @staticmethod
    def _has_quantifiable_results(experience) -> bool:
        """Check if experience has numbers/metrics"""
        if not experience or not isinstance(experience, list):
            return False
        
        text = str(experience).lower()
        number_pattern = r'\b\d+[%\+x]?'
        
        return bool(re.search(number_pattern, text))
    
    @staticmethod
    def _has_ats_unfriendly_chars(text: str) -> bool:
        """Check for ATS-unfriendly characters"""
        unfriendly_chars = ['©', '®', '™', '•', '►', '★']
        return any(char in text for char in unfriendly_chars)
    
    @staticmethod
    def _has_sufficient_keywords(resume: Dict) -> bool:
        """Check for sufficient technical keywords"""
        keywords = ["project", "developed", "implemented", "designed",
                   "managed", "led", "improved", "increased", "achieved"]
        
        text = ResumeQualityChecker._extract_all_text(resume).lower()
        keyword_count = sum(1 for kw in keywords if kw in text)
        
        return keyword_count >= 5
    
    @staticmethod
    def _find_section_headers(text: str) -> List[str]:
        """Find section headers in resume"""
        headers = ["summary", "skills", "experience", "education",
                  "projects", "certifications", "languages"]
        
        text_lower = text.lower()
        found = [h for h in headers if h in text_lower]
        
        return found
    
    @staticmethod
    def _has_complex_formatting(resume: Dict) -> bool:
        """Check if resume has complex formatting that might break in ATS"""
        text = ResumeQualityChecker._extract_all_text(resume)
        
        # Check for unusual patterns that might indicate tables/columns
        if '|' in text and text.count('|') > 10:
            return True
        
        return False


class ResumeQualityAgent:
    """
    Agent in charge of resume quality checking and improvement recommendations
    """
    
    def __init__(self, claude_service=None):
        """Initialize quality agent"""
        self.quality_checker = ResumeQualityChecker(claude_service)
        self.claude_service = claude_service
    
    def evaluate_resume(self, resume_content: Dict) -> Dict:
        """
        Evaluate resume and return comprehensive quality report
        """
        result = self.quality_checker.check_quality(resume_content)
        
        report = {
            "overall_score": result.score,
            "quality_level": result.level.value,
            "summary": self._create_summary(result),
            "section_scores": result.section_scores,
            "critical_issues": result.issues,
            "warnings": result.warnings,
            "suggestions": result.suggestions,
            "strengths": result.strengths,
            "action_items": self._prioritize_actions(result)
        }
        
        # Add AI-powered insights if Claude available
        if self.claude_service:
            report["ai_insights"] = self._get_ai_insights(resume_content, result)
        
        return report
    
    def _create_summary(self, result: QualityCheckResult) -> str:
        """Create human-readable summary"""
        level = result.level.value
        score = result.score
        
        if result.level == QualityLevel.EXCELLENT:
            return f"Your resume is excellent ({score}/100). It's well-structured, professional, and ready to submit."
        elif result.level == QualityLevel.GOOD:
            return f"Your resume is good ({score}/100). With a few improvements, it can be excellent."
        elif result.level == QualityLevel.FAIR:
            return f"Your resume is fair ({score}/100). Consider addressing the suggestions to improve it."
        elif result.level == QualityLevel.POOR:
            return f"Your resume needs improvement ({score}/100). Focus on the critical issues first."
        else:
            return f"Your resume needs major revisions ({score}/100). Start with the critical issues."
    
    def _prioritize_actions(self, result: QualityCheckResult) -> List[Dict]:
        """Prioritize actions for improvement"""
        actions = []
        
        # Critical issues are highest priority
        for issue in result.issues:
            actions.append({"priority": "critical", "action": issue})
        
        # Then warnings
        for warning in result.warnings:
            actions.append({"priority": "high", "action": warning})
        
        # Then suggestions
        for suggestion in result.suggestions[:5]:  # Top 5 suggestions
            actions.append({"priority": "medium", "action": suggestion})
        
        return actions
    
    def _get_ai_insights(self, resume_content: Dict, result: QualityCheckResult) -> Dict:
        """Get AI-powered insights from Claude"""
        if not self.claude_service:
            return {}
        
        import json
        
        prompt = f"""
        Analyze this resume quality check result and provide AI-powered insights:
        
        Overall Score: {result.score}/100
        Quality Level: {result.level.value}
        
        Critical Issues:
        {json.dumps(result.issues, indent=2)}
        
        Suggestions:
        {json.dumps(result.suggestions, indent=2)}
        
        Provide:
        1. Top 3 most impactful improvements
        2. Specific examples to improve resume
        3. Estimated improvement potential
        4. Industry-specific recommendations
        
        Return JSON format.
        """
        
        try:
            response = self.claude_service.client.messages.create(
                model=self.claude_service.model,
                max_tokens=1024,
                messages=[{"role": "user", "content": prompt}]
            )
            
            response_text = response.content[0].text
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            return json.loads(response_text[json_start:json_end])
        except Exception as e:
            return {"error": str(e)}
    
    def get_improvement_plan(self, resume_content: Dict) -> Dict:
        """Generate detailed improvement plan"""
        evaluation = self.evaluate_resume(resume_content)
        
        plan = {
            "current_score": evaluation["overall_score"],
            "goal_score": 90,
            "estimated_improvement": 90 - evaluation["overall_score"],
            "timeline": self._estimate_timeline(evaluation),
            "phases": self._create_improvement_phases(evaluation)
        }
        
        return plan
    
    def _estimate_timeline(self, evaluation: Dict) -> Dict:
        """Estimate time needed for improvements"""
        score = evaluation["overall_score"]
        
        if score >= 80:
            return {"phase_1": "1-2 hours", "phase_2": "1 hour"}
        elif score >= 60:
            return {"phase_1": "3-4 hours", "phase_2": "2-3 hours"}
        else:
            return {"phase_1": "5-8 hours", "phase_2": "4-5 hours"}
    
    def _create_improvement_phases(self, evaluation: Dict) -> List[Dict]:
        """Create phased improvement plan"""
        phases = [
            {
                "phase": "Phase 1: Fix Critical Issues",
                "focus": evaluation["critical_issues"],
                "priority": "must-do"
            },
            {
                "phase": "Phase 2: Address Warnings",
                "focus": evaluation["warnings"],
                "priority": "important"
            },
            {
                "phase": "Phase 3: Implement Suggestions",
                "focus": evaluation["suggestions"][:5],
                "priority": "nice-to-have"
            }
        ]
        
        return [p for p in phases if p["focus"]]
