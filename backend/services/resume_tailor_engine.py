"""
Resume Template Based on Shmuel Toren's Resume Format
Provides consistent structure with placeholder injection for tailoring
"""

import re

class ResumePlaceholders:
    """
    Placeholder definitions for resume sections.
    Used to inject tailored content while maintaining structure.
    """
    
    # Header & Contact
    LOCATION = "{{LOCATION}}"
    RELOCATION_STATUS = "{{RELOCATION_STATUS}}"
    PHONE = "{{PHONE}}"
    EMAIL = "{{EMAIL}}"
    NAME = "{{NAME}}"
    OBJECTIVE = "{{OBJECTIVE}}"
    
    # Summary
    SUMMARY = "{{SUMMARY}}"
    
    # Skills
    PROGRAMMING_LANGUAGES = "{{PROGRAMMING_LANGUAGES}}"
    WEB_DEVELOPMENT = "{{WEB_DEVELOPMENT}}"
    DATABASE = "{{DATABASE}}"
    VERSION_CONTROL = "{{VERSION_CONTROL}}"
    DEVOPS = "{{DEVOPS}}"
    TESTING = "{{TESTING}}"
    TOOLS = "{{TOOLS}}"
    OS = "{{OS}}"
    
    # Languages
    LANGUAGE_1 = "{{LANGUAGE_1}}"
    LANGUAGE_2 = "{{LANGUAGE_2}}"
    LANGUAGE_3 = "{{LANGUAGE_3}}"
    
    # Certifications
    CERTIFICATIONS = "{{CERTIFICATIONS}}"
    
    # Projects
    PROJECTS = "{{PROJECTS}}"
    
    # Experience
    EXPERIENCE = "{{EXPERIENCE}}"


RESUME_TEMPLATE = """
Curriculum Vitae

{location}
Open for relocation

{phone}
{email}

{name}
{objective}

Summary

{summary}

Skills

- Programming:
{programming_languages}
- Web Development:
{web_development}
- Database: {database}
- Version Control: {version_control}
{devops}
{testing}
- {tools}
- {os}

Languages

{language_1}
{language_2}
{language_3}

Certifications

{certifications}

Projects

{projects}

Experience

{experience}
"""


class ResumeTemplateInjector:
    """
    Injects tailored content into resume template while maintaining format.
    Allows consistent styling across multiple tailored resumes.
    """
    
    def __init__(self, template: str = RESUME_TEMPLATE):
        self.template = template
    
    def render(self, data: dict) -> str:
        """
        Render resume template with provided data.
        
        Args:
            data: Dictionary with keys matching ResumePlaceholders
        
        Returns:
            Rendered resume text
        """
        data = data.copy()
        data["summary"] = ResumeTemplateInjector._sanitize_summary_text(
            data.get("summary", "")
        )
        return self.template.format(
            location=data.get("location", ""),
            relocation_status=data.get("relocation_status", ""),
            phone=data.get("phone", ""),
            email=data.get("email", ""),
            name=data.get("name", ""),
            objective=data.get("objective", ""),
            summary=data.get("summary", ""),
            programming_languages=data.get("programming_languages", ""),
            web_development=data.get("web_development", ""),
            database=data.get("database", ""),
            version_control=data.get("version_control", ""),
            devops=data.get("devops", ""),
            testing=data.get("testing", ""),
            tools=data.get("tools", ""),
            os=data.get("os", ""),
            language_1=data.get("language_1", ""),
            language_2=data.get("language_2", ""),
            language_3=data.get("language_3", ""),
            certifications=data.get("certifications", ""),
            projects=data.get("projects", ""),
            experience=data.get("experience", "")
        )
    
    @staticmethod
    def create_tailored_data(base_resume: dict, job_description: str = None, 
                             tailored_sections: dict = None) -> dict:
        """
        Create data dictionary for template rendering with optional tailoring.
        
        Args:
            base_resume: Parsed resume dictionary
            job_description: Job description for context (optional)
            tailored_sections: Sections to override/tailor (optional)
        
        Returns:
            Data dictionary ready for template rendering
        """
        data = {
            "location": base_resume.get("location", ""),
            "relocation_status": base_resume.get("relocation_status", ""),
            "phone": base_resume.get("phone", ""),
            "email": base_resume.get("email", ""),
            "name": base_resume.get("name", ""),
            "objective": base_resume.get("objective", ""),
            "summary": ResumeTemplateInjector._sanitize_summary_text(
                base_resume.get("summary", "")
            ),
            "programming_languages": ResumeTemplateInjector._format_skills(
                base_resume.get("programming_languages", [])
            ),
            "web_development": base_resume.get("web_development", ""),
            "database": base_resume.get("database", ""),
            "version_control": base_resume.get("version_control", ""),
            "devops": ResumeTemplateInjector._format_section(
                base_resume.get("devops", "")
            ),
            "testing": ResumeTemplateInjector._format_section(
                base_resume.get("testing", "")
            ),
            "tools": base_resume.get("tools", ""),
            "os": base_resume.get("os", ""),
            "language_1": base_resume.get("language_1", ""),
            "language_2": base_resume.get("language_2", ""),
            "language_3": base_resume.get("language_3", ""),
            "certifications": ResumeTemplateInjector._format_list(
                base_resume.get("certifications", [])
            ),
            "projects": ResumeTemplateInjector._format_list(
                base_resume.get("projects", [])
            ),
            "experience": ResumeTemplateInjector._format_list(
                base_resume.get("experience", [])
            )
        }
        
        # Override with tailored sections if provided
        if tailored_sections:
            data.update(tailored_sections)
        
        return data
    
    @staticmethod
    def _format_skills(skills: list) -> str:
        """Format skills list with proper formatting"""
        if isinstance(skills, str):
            return skills
        if not skills:
            return ""
        return ", ".join(str(s) for s in skills)
    
    @staticmethod
    def _format_list(items: list) -> str:
        """Format list items with line breaks"""
        if isinstance(items, str):
            return items
        if not items:
            return ""
        return "\n".join(f"- {item}" if not str(item).startswith("-") else item 
                        for item in items)
    
    @staticmethod
    def _format_section(content: str) -> str:
        """Format section content with proper prefix"""
        if not content:
            return ""
        if isinstance(content, list):
            return f"- {', '.join(content)}"
        if not str(content).startswith("-"):
            return f"- {content}"
        return content

    @staticmethod
    def _sanitize_summary_text(summary: str) -> str:
        """Remove redundant 'Summary' prefix from summary text."""
        if not summary or not isinstance(summary, str):
            return ""
        normalized = summary.strip()
        match = re.match(r'^(summary[:\-\s]+)(.*)$', normalized, flags=re.IGNORECASE)
        if match:
            return match.group(2).strip()
        return normalized


class TailorEngine:
    """
    Tailors resumes for specific jobs while maintaining consistent format.
    Injects job-relevant content using Claude AI and template system.
    """
    
    def __init__(self, claude_service=None, template_injector=None):
        """Initialize tailor engine with optional Claude service"""
        self.claude_service = claude_service
        self.injector = template_injector or ResumeTemplateInjector()
    
    def tailor_for_job(self, base_resume: dict, job_description: str, 
                      matched_skills: list = None) -> dict:
        """
        Tailor resume for specific job.
        
        Args:
            base_resume: Parsed resume dictionary
            job_description: Job description text
            matched_skills: List of matched skills
        
        Returns:
            Dictionary with tailored resume data and rendered text
        """
        if not matched_skills:
            matched_skills = []
        
        # If Claude service available, get AI-tailored content
        if self.claude_service:
            tailored = self._get_ai_tailored_sections(
                base_resume, job_description, matched_skills
            )
        else:
            tailored = self._get_heuristic_tailored_sections(
                base_resume, matched_skills
            )
        
        # Create data with tailored sections
        data = self.injector.create_tailored_data(base_resume, job_description, tailored)
        rendered = self.injector.render(data)
        
        return {
            "tailored_data": data,
            "rendered_text": rendered,
            "tailored_sections": tailored,
            "matched_skills": matched_skills
        }
    
    def _get_ai_tailored_sections(self, base_resume: dict, job_description: str,
                                  matched_skills: list) -> dict:
        """Get AI-generated tailored content from Claude"""
        if not self.claude_service:
            return {}
        
        import json
        prompt = f"""
        Tailor this resume content for the job. Return JSON with:
        - objective: 1-line updated objective matching job
        - summary: 2-3 sentences emphasizing matched skills: {', '.join(matched_skills[:3])}
        - programming_languages: Reordered languages with job-relevant first
        - tailored_sections: List of changes made
        
        Base Resume:
        {json.dumps(base_resume, indent=2)}
        
        Job Description:
        {job_description}
        
        Matched Skills: {', '.join(matched_skills)}
        
        Return ONLY valid JSON.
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
            tailored = json.loads(response_text[json_start:json_end])
            return tailored
        except Exception as e:
            return {}
    
    def _get_heuristic_tailored_sections(self, base_resume: dict,
                                        matched_skills: list) -> dict:
        """Get heuristic tailored content (no Claude)"""
        tailored = {}
        
        if matched_skills:
            # Reorder skills to put matched ones first
            all_skills = base_resume.get("programming_languages", [])
            if isinstance(all_skills, str):
                all_skills = [s.strip() for s in all_skills.split(",")]
            
            reordered = []
            for skill in matched_skills:
                if skill in all_skills:
                    reordered.append(skill)
            
            for skill in all_skills:
                if skill not in reordered:
                    reordered.append(skill)
            
            tailored["programming_languages"] = ResumeTemplateInjector._format_skills(
                reordered
            )
        
        return tailored
    
    def generate_multiple_tailored_versions(self, base_resume: dict, 
                                           jobs: list) -> list:
        """
        Generate multiple tailored resume versions for different jobs.
        
        Args:
            base_resume: Base resume dictionary
            jobs: List of job dictionaries with 'description' and 'matched_skills'
        
        Returns:
            List of tailored resume results
        """
        results = []
        for job in jobs:
            result = self.tailor_for_job(
                base_resume,
                job.get("description", ""),
                job.get("matched_skills", [])
            )
            result["job_title"] = job.get("title", "")
            results.append(result)
        
        return results
