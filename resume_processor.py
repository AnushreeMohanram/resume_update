import os
import PyPDF2
import uuid
import re
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT, TA_CENTER

class ResumeProcessor:
    def __init__(self):
        os.makedirs('generated_resumes', exist_ok=True)
    
    def extract_text_from_pdf(self, pdf_path):
        """Extract text content from PDF resume"""
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text()
                return text.strip()
        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")
    
    def update_resume_for_job(self, resume_content, job_description):
        """Update resume based on job description using keyword matching and formatting"""
        try:
            # Extract keywords from job description
            job_keywords = self.extract_keywords(job_description.lower())
            
            # Split resume into sections
            sections = self.parse_resume_sections(resume_content)
            
            # Update each section
            updated_sections = {}
            
            # Update summary/objective
            if 'summary' in sections or 'objective' in sections:
                summary_section = sections.get('summary', sections.get('objective', ''))
                updated_summary = self.enhance_summary(summary_section, job_keywords, job_description)
                updated_sections['PROFESSIONAL SUMMARY'] = updated_summary
            
            # Update skills section
            if 'skills' in sections:
                skills_section = sections['skills']
                updated_skills = self.enhance_skills(skills_section, job_keywords)
                updated_sections['TECHNICAL SKILLS'] = updated_skills
            
            # Update experience section
            if 'experience' in sections:
                experience_section = sections['experience']
                updated_experience = self.enhance_experience(experience_section, job_keywords)
                updated_sections['PROFESSIONAL EXPERIENCE'] = updated_experience
            
            # Keep other sections as they are
            for section_name, content in sections.items():
                if section_name.lower() not in ['summary', 'objective', 'skills', 'experience']:
                    updated_sections[section_name.upper()] = content
            
            # Reconstruct the resume
            updated_resume = self.reconstruct_resume(updated_sections, resume_content)
            
            return updated_resume
            
        except Exception as e:
            raise Exception(f"Error updating resume: {str(e)}")
    
    def extract_keywords(self, job_description):
        """Extract important keywords from job description"""
        # Common technical keywords
        tech_keywords = [
            'python', 'javascript', 'java', 'react', 'angular', 'vue', 'node.js', 'django', 'flask',
            'sql', 'mongodb', 'postgresql', 'aws', 'azure', 'docker', 'kubernetes', 'git', 'jenkins',
            'agile', 'scrum', 'api', 'rest', 'graphql', 'microservices', 'machine learning', 'ai',
            'data science', 'analytics', 'cloud', 'devops', 'ci/cd', 'testing', 'automation'
        ]
        
        # Extract matching keywords
        found_keywords = []
        for keyword in tech_keywords:
            if keyword in job_description:
                found_keywords.append(keyword)
        
        # Also extract action verbs
        action_verbs = [
            'developed', 'created', 'built', 'implemented', 'designed', 'managed', 'led', 'coordinated',
            'analyzed', 'optimized', 'improved', 'increased', 'reduced', 'delivered', 'maintained',
            'collaborated', 'communicated', 'trained', 'mentored', 'resolved', 'troubleshot'
        ]
        
        for verb in action_verbs:
            if verb in job_description:
                found_keywords.append(verb)
        
        return found_keywords
    
    def parse_resume_sections(self, resume_content):
        """Parse resume content into sections"""
        sections = {}
        lines = resume_content.split('\n')
        current_section = None
        current_content = []
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Check if this is a section header
            if self.is_section_header(line):
                if current_section:
                    sections[current_section] = '\n'.join(current_content).strip()
                current_section = self.get_section_name(line)
                current_content = []
            else:
                current_content.append(line)
        
        # Add the last section
        if current_section and current_content:
            sections[current_section] = '\n'.join(current_content).strip()
        
        return sections
    
    def is_section_header(self, line):
        """Check if a line is a section header"""
        section_keywords = ['experience', 'education', 'skills', 'summary', 'objective', 'contact', 'projects']
        line_lower = line.lower()
        return any(keyword in line_lower for keyword in section_keywords) or line.isupper()
    
    def get_section_name(self, header_line):
        """Extract section name from header line"""
        header_lower = header_line.lower()
        if 'experience' in header_lower:
            return 'experience'
        elif 'education' in header_lower:
            return 'education'
        elif 'skills' in header_lower:
            return 'skills'
        elif 'summary' in header_lower or 'objective' in header_lower:
            return 'summary'
        else:
            return header_line.lower()
    
    def enhance_summary(self, summary, keywords, job_description):
        """Enhance the summary section with job-relevant keywords"""
        if not summary:
            return "Experienced professional seeking new opportunities."
        
        # Add relevant keywords to summary
        enhanced_summary = summary
        for keyword in keywords[:5]:  # Use top 5 keywords
            if keyword not in summary.lower():
                enhanced_summary += f" Skilled in {keyword}."
        
        return enhanced_summary
    
    def enhance_skills(self, skills, keywords):
        """Enhance skills section with job-relevant keywords"""
        if not skills:
            return "Technical skills and competencies."
        
        # Add missing keywords to skills
        enhanced_skills = skills
        for keyword in keywords:
            if keyword not in skills.lower():
                enhanced_skills += f", {keyword}"
        
        return enhanced_skills
    
    def enhance_experience(self, experience, keywords):
        """Enhance experience section with action verbs and keywords"""
        if not experience:
            return experience
        
        lines = experience.split('\n')
        enhanced_lines = []
        
        for line in lines:
            if line.strip().startswith('•') or line.strip().startswith('-'):
                # Enhance bullet points with action verbs
                enhanced_line = self.enhance_bullet_point(line, keywords)
                enhanced_lines.append(enhanced_line)
            else:
                enhanced_lines.append(line)
        
        return '\n'.join(enhanced_lines)
    
    def enhance_bullet_point(self, bullet_point, keywords):
        """Enhance a single bullet point with action verbs and keywords"""
        # Add action verbs if not present
        action_verbs = ['developed', 'created', 'implemented', 'designed', 'managed', 'led']
        
        for verb in action_verbs:
            if verb not in bullet_point.lower():
                bullet_point = bullet_point.replace('•', f'• {verb.title()}')
                break
        
        return bullet_point
    
    def reconstruct_resume(self, sections, original_content):
        """Reconstruct the resume from updated sections"""
        # Get the original name and contact info
        lines = original_content.split('\n')
        header_lines = []
        
        for line in lines:
            if not self.is_section_header(line) and line.strip():
                header_lines.append(line)
            else:
                break
        
        # Build the updated resume
        updated_resume = '\n'.join(header_lines) + '\n\n'
        
        # Add sections in order
        section_order = ['PROFESSIONAL SUMMARY', 'PROFESSIONAL EXPERIENCE', 'TECHNICAL SKILLS', 'EDUCATION']
        
        for section_name in section_order:
            if section_name in sections:
                updated_resume += f"{section_name}\n{sections[section_name]}\n\n"
        
        # Add any remaining sections
        for section_name, content in sections.items():
            if section_name not in section_order:
                updated_resume += f"{section_name}\n{content}\n\n"
        
        return updated_resume.strip()
    
    def generate_pdf(self, resume_content):
        """Generate a PDF from the updated resume content"""
        try:
            # Generate unique filename
            filename = f"updated_resume_{uuid.uuid4().hex[:8]}.pdf"
            filepath = os.path.join('generated_resumes', filename)
            
            # Create PDF document
            doc = SimpleDocTemplate(filepath, pagesize=letter)
            styles = getSampleStyleSheet()
            story = []
            
            # Custom styles
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=16,
                spaceAfter=12,
                alignment=TA_CENTER
            )
            
            section_style = ParagraphStyle(
                'SectionHeader',
                parent=styles['Heading2'],
                fontSize=14,
                spaceAfter=6,
                spaceBefore=12
            )
            
            body_style = ParagraphStyle(
                'BodyText',
                parent=styles['Normal'],
                fontSize=11,
                spaceAfter=6,
                alignment=TA_LEFT
            )
            
            # Split content into sections and process
            lines = resume_content.split('\n')
            current_section = ""
            
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                
                # Check if this is a section header (all caps or ends with colon)
                if (line.isupper() or line.endswith(':') or 
                    any(keyword in line.lower() for keyword in ['experience', 'education', 'skills', 'summary', 'objective'])):
                    current_section = line
                    story.append(Paragraph(line, section_style))
                    story.append(Spacer(1, 6))
                else:
                    # Regular content
                    story.append(Paragraph(line, body_style))
                    story.append(Spacer(1, 3))
            
            # Build PDF
            doc.build(story)
            
            return filename
            
        except Exception as e:
            raise Exception(f"Error generating PDF: {str(e)}")
    
    def analyze_job_description(self, job_description):
        """Analyze job description to extract key requirements"""
        try:
            keywords = self.extract_keywords(job_description.lower())
            
            analysis = f"""
Job Description Analysis:
Key Skills Found: {', '.join(keywords[:10])}
Total Keywords Identified: {len(keywords)}

This analysis will be used to enhance your resume with relevant keywords and skills.
            """
            
            return analysis.strip()
            
        except Exception as e:
            raise Exception(f"Error analyzing job description: {str(e)}")
