from langchain_ollama import OllamaLLM
from backend.config import settings
import re

class TitleGeneratorService:
    def __init__(self):
        self.llm = OllamaLLM(model=settings.LLM_MODEL)
    
    def generate_title(self, transcript: str) -> str:
        """Generate a concise, descriptive title from transcript"""
        # Use first 1500 chars for context
        sample = transcript[:1500]
        
        prompt = f"""Based on this lecture transcript, generate a SHORT, descriptive title (maximum 6 words).

Requirements:
- Focus on the main topic or subject
- Be specific and clear
- Use title case
- NO quotes, NO punctuation at the end
- Must be under 50 characters

Examples of good titles:
- "Introduction to Machine Learning"
- "Computer Science vs Information Technology"
- "Understanding Cyber Security Basics"
- "Python Programming Fundamentals"

Transcript excerpt:
{sample}

Generate the title (maximum 6 words):"""
        
        title = self.llm.invoke(prompt).strip()
        
        # Clean up the title
        title = title.replace('"', '').replace("'", '').strip()
        title = title.rstrip('.!?,;:')
        
        # Remove common prefixes
        prefixes = ['Title:', 'Lecture:', 'Topic:', 'Subject:', 'About:']
        for prefix in prefixes:
            if title.startswith(prefix):
                title = title[len(prefix):].strip()
        
        # Limit length
        if len(title) > 60:
            # Try to cut at word boundary
            title = title[:57] + "..."
        
        # Ensure it's not empty
        if not title or len(title) < 3:
            title = "Untitled Lecture"
        
        return title

title_generator_service = TitleGeneratorService()