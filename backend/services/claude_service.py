import anthropic
import json

class ClaudeService:
    def __init__(self, api_key: str):
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = "claude-3-5-sonnet-20241022"
    
    def match_job_skills(self, resume_content: dict, job_description: str) -> dict:
        """Analyze if resume matches job requirements"""
        prompt = f"""
        Analyze if this resume matches the job description. Return JSON with:
        - match_score (0-100)
        - matched_skills (list)
        - missing_skills (list)
        - overall_fit (string: high/medium/low)
        
        Resume:
        {json.dumps(resume_content, indent=2)}
        
        Job Description:
        {job_description}
        
        Return ONLY valid JSON.
        """
        
        message = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        try:
            response_text = message.content[0].text
            # Extract JSON from response
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            return json.loads(response_text[json_start:json_end])
        except:
            return {
                "match_score": 0,
                "matched_skills": [],
                "missing_skills": [],
                "overall_fit": "low"
            }
    
    def tailor_resume(self, resume_content: dict, job_description: str, matched_skills: list) -> dict:
        """Tailor resume to specific job"""
        prompt = f"""
        Tailor this resume to match the job description. Focus on:
        1. Highlight matched skills: {', '.join(matched_skills)}
        2. Reorder content to prioritize job-relevant information
        3. Update summary/objective for this specific role
        
        Return JSON with:
        - tailored_content (modified resume as dict)
        - changes_made (list of string descriptions of changes)
        
        Resume:
        {json.dumps(resume_content, indent=2)}
        
        Job Description:
        {job_description}
        
        Return ONLY valid JSON.
        """
        
        message = self.client.messages.create(
            model=self.model,
            max_tokens=2048,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        try:
            response_text = message.content[0].text
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            return json.loads(response_text[json_start:json_end])
        except:
            return {
                "tailored_content": resume_content,
                "changes_made": []
            }
    
    def generate_cover_letter(self, resume_content: dict, job_description: str, 
                             company_name: str, job_title: str, github_projects: list) -> dict:
        """Generate customized cover letter"""
        projects_summary = "\n".join([
            f"- {p['repo_name']}: {p['description']}"
            for p in github_projects
        ])
        
        prompt = f"""
        Write a professional cover letter for this job application. Include:
        1. Specific mention of relevant GitHub projects:
        {projects_summary}
        2. How the resume skills match the job requirements
        3. Enthusiasm for the role and company
        4. Call to action
        
        Resume:
        {json.dumps(resume_content, indent=2)}
        
        Job Title: {job_title}
        Company: {company_name}
        Job Description: {job_description}
        
        Return JSON with:
        - cover_letter (full cover letter text)
        - key_points (list of main arguments)
        """
        
        message = self.client.messages.create(
            model=self.model,
            max_tokens=1500,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        try:
            response_text = message.content[0].text
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            return json.loads(response_text[json_start:json_end])
        except:
            return {
                "cover_letter": "",
                "key_points": []
            }
    
    def chat_with_agent(self, messages: list) -> str:
        """Chat interface for user interaction with Claude"""
        response = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            system="""You are an AI Job Matching Assistant. Help users:
1. Find job opportunities from WhatsApp chats
2. Tailor resumes for specific jobs
3. Generate cover letters
4. Track job applications
5. Connect GitHub projects to job requirements

Be conversational and helpful. Ask clarifying questions when needed.""",
            messages=messages
        )
        
        return response.content[0].text
