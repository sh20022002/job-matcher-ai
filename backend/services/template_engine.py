"""
Template Engine for Resume Tailoring
Provides consistent placeholder-based resume formatting
"""
import re
from typing import Dict, List, Any, Optional
from pathlib import Path


class TemplateEngine:
    """
    HTML template engine with placeholder support for resume formatting.
    Uses {{PLACEHOLDER}} for single values and {{#SECTION}}...{{/SECTION}} for loops.
    """
    
    def __init__(self, template_path: Optional[str] = None):
        """Initialize with template file path"""
        if template_path is None:
            template_path = Path(__file__).parent.parent / "templates" / "resume_template.html"
        
        self.template_path = template_path
        self.template_content = self._load_template()
    
    def _load_template(self) -> str:
        """Load template from file"""
        try:
            with open(self.template_path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"Template file not found: {self.template_path}")
    
    def render(self, data: Dict[str, Any]) -> str:
        """
        Render template with provided data
        
        Args:
            data: Dictionary with keys matching placeholders
        
        Returns:
            Rendered HTML string
        """
        result = self.template_content
        
        # Process conditional sections first {{#IF_KEY}}...{{/IF_KEY}}
        result = self._process_conditionals(result, data)
        
        # Process loops {{#ITEMS}}...{{/ITEMS}}
        result = self._process_loops(result, data)
        
        # Process simple placeholders {{PLACEHOLDER}}
        result = self._process_placeholders(result, data)
        
        return result
    
    def _process_conditionals(self, template: str, data: Dict[str, Any]) -> str:
        """
        Process conditional sections: {{#IF_KEY}}...{{/IF_KEY}}
        Removes section if KEY is empty/false/None
        """
        pattern = r'\{\{#IF_([A-Za-z0-9_]+)\}\}(.*?)\{\{/IF_\1\}\}'
        
        def get_data_value(key_name: str):
            candidates = [key_name]
            if key_name == "summary":
                candidates.append("professional_summary")
            if key_name.startswith("professional_"):
                candidates.append(key_name.replace("professional_", ""))
            for candidate in candidates:
                if data.get(candidate) is not None and self._is_truthy(data[candidate]):
                    return data[candidate]
            return None

        def replace_conditional(match):
            key = match.group(1)
            content = match.group(2)
            data_key = key.lower()
            
            # Check if data exists and is not empty for any alias
            if get_data_value(data_key):
                if re.search(r'\{\{#', content):
                    return content
                return self._process_placeholders(content, data)
            return ""
        
        return re.sub(pattern, replace_conditional, template, flags=re.DOTALL)
    
    def _process_loops(self, template: str, data: Dict[str, Any]) -> str:
        """
        Process loop sections: {{#ITEMS}}...{{/ITEMS}}
        Repeats content for each item in array
        """
        pattern = r'\{\{#([A-Za-z0-9_]+)\}\}(.*?)\{\{/\1\}\}'
        
        def replace_loop(match):
            key = match.group(1)
            content = match.group(2)
            data_key = key.lower()
            
            items = data.get(data_key, [])
            if not isinstance(items, list):
                return ""
            
            result = ""
            for item in items:
                item_result = content
                if isinstance(item, dict):
                    item_result = self._process_placeholders(item_result, item)
                result += item_result
            
            return result
        
        return re.sub(pattern, replace_loop, template, flags=re.DOTALL)
    
    def _process_placeholders(self, template: str, data: Dict[str, Any]) -> str:
        """
        Replace simple placeholders: {{PLACEHOLDER}}
        """
        pattern = r'\{\{([A-Za-z0-9_]+)\}\}'
        
        def replace_placeholder(match):
            key = match.group(1)
            data_key = key.lower()
            value = data.get(data_key, "")
            if value:
                return str(value)
            if data_key == "summary" and data.get("professional_summary"):
                return str(data.get("professional_summary"))
            if data_key.startswith("professional_"):
                fallback = data.get(data_key.replace("professional_", ""))
                if fallback:
                    return str(fallback)
            return ""
        
        return re.sub(pattern, replace_placeholder, template)
    
    @staticmethod
    def _is_truthy(value: Any) -> bool:
        """Check if value is truthy for conditionals"""
        if value is None or value is False:
            return False
        if isinstance(value, str):
            return len(value.strip()) > 0
        if isinstance(value, (list, dict)):
            return len(value) > 0
        return bool(value)
    
    @staticmethod
    def format_resume_data(resume_content: Dict[str, Any], 
                          tailored_sections: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Format resume data for template rendering.
        
        Args:
            resume_content: Parsed resume dictionary
            tailored_sections: Optional dictionary of tailored content to override defaults
        
        Returns:
            Formatted data ready for template rendering
        """
        data = {
            "full_name": resume_content.get("name", ""),
            "email": resume_content.get("contact", {}).get("email", ""),
            "phone": resume_content.get("contact", {}).get("phone", ""),
            "location": resume_content.get("contact", {}).get("location", ""),
            "professional_summary": resume_content.get("summary", ""),
            "skills": [{"skill_name": skill} for skill in resume_content.get("skills", [])],
            "experience": TemplateEngine._format_experience(resume_content.get("experience", [])),
            "education": TemplateEngine._format_education(resume_content.get("education", [])),
            "projects": TemplateEngine._format_projects(resume_content.get("projects", [])),
            "certifications": TemplateEngine._format_certifications(resume_content.get("certifications", [])),
        }
        
        # Override with tailored sections if provided
        if tailored_sections:
            data.update(tailored_sections)
        
        return data
    
    @staticmethod
    def _format_experience(experiences: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Format experience entries for template"""
        formatted = []
        for exp in experiences:
            formatted.append({
                "job_title": exp.get("position", exp.get("job_title", "")),
                "company_name": exp.get("company", exp.get("company_name", "")),
                "location": exp.get("location", ""),
                "start_date": exp.get("start_date", ""),
                "end_date": exp.get("end_date", ""),
                "job_description": exp.get("description", exp.get("job_description", "")),
            })
        return formatted
    
    @staticmethod
    def _format_education(educations: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Format education entries for template"""
        formatted = []
        for edu in educations:
            formatted.append({
                "degree": edu.get("degree", ""),
                "institution": edu.get("institution", edu.get("school", "")),
                "location": edu.get("location", ""),
                "graduation_date": edu.get("graduation_date", edu.get("date", "")),
                "field_of_study": edu.get("field", edu.get("field_of_study", "")),
            })
        return formatted
    
    @staticmethod
    def _format_projects(projects: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Format project entries for template"""
        formatted = []
        for proj in projects:
            formatted.append({
                "project_name": proj.get("name", proj.get("project_name", "")),
                "project_date": proj.get("date", proj.get("project_date", "")),
                "project_tech": proj.get("technologies", proj.get("project_tech", "")),
                "project_description": proj.get("description", proj.get("project_description", "")),
            })
        return formatted
    
    @staticmethod
    def _format_certifications(certifications: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Format certification entries for template"""
        formatted = []
        for cert in certifications:
            formatted.append({
                "certification_name": cert.get("name", cert.get("certification_name", "")),
                "certification_date": cert.get("date", cert.get("certification_date", "")),
                "issuer": cert.get("issuer", ""),
            })
        return formatted
