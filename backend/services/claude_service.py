import anthropic
import json
from backend.services.template_engine import TemplateEngine
from backend.services.resume_tailor_engine import TailorEngine, ResumeTemplateInjector
from backend.services.resume_quality_checker import ResumeQualityAgent

class ClaudeService:
    def __init__(self, api_key: str):
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = "claude-3-5-sonnet-20241022"
        self.template_engine = TemplateEngine()
        self.tailor_engine = TailorEngine(claude_service=self)
        self.injector = ResumeTemplateInjector()
        self.quality_agent = ResumeQualityAgent()
    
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
        """
        Tailor resume for specific job using the TailorEngine.
        Injects matched skills into resume while maintaining consistent format.
        """
        result = self.tailor_engine.tailor_for_job(
            base_resume=resume_content,
            job_description=job_description,
            matched_skills=matched_skills
        )
        
        return {
            "tailored_content": result["tailored_data"],
            "rendered_text": result["rendered_text"],
            "changes_made": result.get("tailored_sections", []),
            "matched_skills": matched_skills
        }
    
    def generate_cover_letter(self, resume_content: dict, job_description: str, 
                             company_name: str, job_title: str, github_projects: list) -> dict:
        """
        Generate customized cover letter using consistent template formatting.
        """
        projects_summary = "\n".join([
            f"- {p.get('repo_name', p.get('name', 'Project'))}: {p.get('description', '')}"
            for p in github_projects
        ])
        
        candidate_name = resume_content.get("name", "Candidate")
        
        prompt = f"""
        Write a professional cover letter for this job application. Return JSON with:
        - cover_letter: Complete cover letter (3-4 paragraphs, ~200-250 words)
        - key_points: Array of 3-4 main selling points
        - opening: Opening paragraph (1-2 sentences)
        - closing: Closing paragraph (1-2 sentences)
        
        Guidelines:
        1. Address to: {company_name} (if company hiring for {job_title})
        2. Highlight these technical skills if they match: Include relevant GitHub projects
        3. Connect resume strengths to job requirements
        4. Show enthusiasm and specific knowledge of company/role
        
        Candidate: {candidate_name}
        GitHub Projects:
        {projects_summary}
        
        Job Title: {job_title}
        Company: {company_name}
        Job Description: {job_description}
        
        Candidate Skills: {', '.join(resume_content.get('skills', [])[:5])}
        
        Return ONLY valid JSON with no markdown or extra text.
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
            letter_data = json.loads(response_text[json_start:json_end])
            
            # Format with consistent placeholder system
            return {
                "cover_letter": letter_data.get("cover_letter", ""),
                "key_points": letter_data.get("key_points", []),
                "opening": letter_data.get("opening", ""),
                "closing": letter_data.get("closing", ""),
                "metadata": {
                    "company": company_name,
                    "job_title": job_title,
                    "candidate": candidate_name,
                    "format": "placeholder-based"
                }
            }
        except Exception as e:
            return {
                "cover_letter": "",
                "key_points": [],
                "opening": "",
                "closing": "",
                "error": str(e)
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
    
    def check_resume_quality(self, resume_content: dict) -> dict:
        """
        Check resume quality and return comprehensive assessment
        
        Args:
            resume_content: Parsed resume dictionary
            
        Returns:
            Dictionary with quality assessment including:
            - overall_score: 0-100 score
            - quality_level: excellent/good/fair/poor/critical
            - critical_issues: List of must-fix issues
            - suggestions: List of improvements
            - strengths: Identified strengths
            - action_items: Prioritized action items
        """
        report = self.quality_agent.evaluate_resume(resume_content)
        return report
    
    def get_improvement_plan(self, resume_content: dict) -> dict:
        """
        Generate phased improvement plan for resume
        
        Args:
            resume_content: Parsed resume dictionary
            
        Returns:
            Dictionary with improvement phases:
            - current_score: Current quality score
            - goal_score: Target quality score (90)
            - estimated_improvement: Points to gain
            - timeline: Estimated time for each phase
            - phases: List of improvement phases with priorities
        """
        plan = self.quality_agent.get_improvement_plan(resume_content)
        return plan
    
    def tailor_and_assess(self, resume_content: dict, job_description: str, 
                         matched_skills: list) -> dict:
        """
        Tailor resume for job and assess quality of tailored version
        
        Args:
            resume_content: Base resume
            job_description: Target job description
            matched_skills: Skills matched to the job
            
        Returns:
            Dictionary with both tailored content and quality assessment
        """
        # Tailor the resume
        tailored = self.tailor_resume(resume_content, job_description, matched_skills)
        
        # Assess quality of tailored version
        quality = self.check_resume_quality(tailored["tailored_content"])
        
        return {
            "tailored_resume": tailored,
            "quality_assessment": quality,
            "ready_to_apply": quality["overall_score"] >= 75,
            "tailoring_quality": "excellent" if quality["overall_score"] >= 85 else "good"
        }
    
    def batch_assess_quality(self, resumes: list) -> list:
        """
        Assess quality of multiple resumes
        
        Args:
            resumes: List of resume dictionaries
            
        Returns:
            List of quality assessments
        """
        results = []
        for resume in resumes:
            report = self.check_resume_quality(resume)
            results.append({
                "resume_id": resume.get("id", "unknown"),
                "overall_score": report["overall_score"],
                "quality_level": report["quality_level"],
                "critical_issues_count": len(report["critical_issues"]),
                "suggestions_count": len(report["suggestions"])
            })
        return results
    
    def get_ai_insights(self, resume_content: dict, quality_report: dict) -> dict:
        """
        Get AI-powered insights on resume quality and improvements
        
        Args:
            resume_content: Resume to analyze
            quality_report: Quality assessment report
            
        Returns:
            Dictionary with AI insights and recommendations
        """
        issues_str = "\n".join(quality_report.get("critical_issues", [])[:3])
        suggestions_str = "\n".join(quality_report.get("suggestions", [])[:3])
        
        prompt = f"""
        Based on this resume and quality assessment, provide constructive, actionable AI insights.
        
        Resume Summary:
        Name: {resume_content.get('name', 'Unknown')}
        Skills: {', '.join(resume_content.get('skills', [])[:5])}
        Experience: {len(resume_content.get('experience', []))} entries
        
        Quality Score: {quality_report.get('overall_score', 0)}/100
        Level: {quality_report.get('quality_level', 'unknown')}
        
        Critical Issues:
        {issues_str or 'None'}
        
        Suggestions:
        {suggestions_str or 'None'}
        
        Please provide:
        1. Top 3 quick wins for immediate improvement
        2. Long-term resume building recommendations
        3. Industry-specific best practices
        
        Format as JSON with these keys: quick_wins, long_term_recommendations, industry_tips
        """
        
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            response_text = message.content[0].text
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            insights = json.loads(response_text[json_start:json_end])
            return insights
            
        except Exception as e:
            return {
                "quick_wins": ["Focus on clear, quantifiable achievements"],
                "long_term_recommendations": ["Build your skills in trending technologies"],
                "industry_tips": ["Tailor your resume for each job application"],
                "error": str(e)
            }
