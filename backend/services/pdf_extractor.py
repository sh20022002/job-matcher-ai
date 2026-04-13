import PyPDF2
import json
import re
from typing import Optional

class PDFResumeExtractor:
    @staticmethod
    def extract_from_pdf(pdf_path: str) -> dict:
        """Extract resume content from PDF and structure as JSON"""
        try:
            with open(pdf_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for page in reader.pages:
                    text += page.extract_text() + "\n"
            
            return PDFResumeExtractor._structure_resume(text)
        except Exception as e:
            return {"error": str(e), "raw_text": ""}
    
    @staticmethod
    def _structure_resume(text: str) -> dict:
        """Parse unstructured resume text into structured JSON"""
        resume = {
            "name": "",
            "contact": {},
            "summary": "",
            "skills": [],
            "experience": [],
            "education": [],
            "projects": [],
            "raw_text": text
        }
        
        # Extract name (usually first line)
        lines = text.split('\n')
        if lines:
            resume["name"] = lines[0].strip()
        
        # Extract email and phone
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        emails = re.findall(email_pattern, text)
        if emails:
            resume["contact"]["email"] = emails[0]
        
        phone_pattern = r'(\+?1?)[\s.-]?\(?[0-9]{3}\)?[\s.-]?[0-9]{3}[\s.-]?[0-9]{4}'
        phones = re.findall(phone_pattern, text)
        if phones:
            resume["contact"]["phone"] = phones[0]
        
        # Extract skills (look for skill keywords)
        skill_keywords = [
            'Python', 'JavaScript', 'Java', 'C++', 'SQL', 'MongoDB',
            'React', 'FastAPI', 'Django', 'Node.js', 'AWS', 'Docker',
            'Git', 'REST API', 'GraphQL', 'Machine Learning', 'Data Science'
        ]
        
        found_skills = [skill for skill in skill_keywords if skill.lower() in text.lower()]
        resume["skills"] = list(set(found_skills))
        
        # Extract sections (simple approach)
        experience_keywords = ['Experience', 'Work Experience', 'Professional Experience']
        education_keywords = ['Education', 'Degree', 'University']
        
        for keyword in experience_keywords:
            if keyword.lower() in text.lower():
                resume["experience"] = [{"position": "See raw_text for details"}]
        
        for keyword in education_keywords:
            if keyword.lower() in text.lower():
                resume["education"] = [{"institution": "See raw_text for details"}]
        
        return resume
