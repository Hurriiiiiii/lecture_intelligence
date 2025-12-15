
from langchain_ollama import OllamaLLM
from backend.config import settings
from backend.utils.chunking import chunk_text
from typing import Tuple

class SummarizationService:
    def __init__(self):
        print(f"Loading LLM: {settings.LLM_MODEL}")
        self.llm = OllamaLLM(model=settings.LLM_MODEL)
        print("✅ LLM loaded")
    
    def generate_abstract(self, text: str) -> str:
        """Generate brief 2-3 sentence abstract"""
        # Use first 2000 chars for context
        sample = text[:2000]
        
        prompt = f"""You are summarizing a lecture transcript. Write a clear, professional 2-3 sentence abstract.

Focus on:
- What is the main topic/subject?
- What key question or problem does it address?
- What is the main takeaway or conclusion?

Do NOT mention:
- Timestamps or technical formatting
- "This transcript discusses..."
- JSON data or technical artifacts

Transcript excerpt:
{sample}

Write the abstract (2-3 sentences):"""
        
        result = self.llm.invoke(prompt).strip()
        
        # Remove common bad patterns
        result = result.replace("Here is a", "This lecture")
        result = result.replace("Here is an", "This lecture")
        result = result.replace("The transcript", "This lecture")
        result = result.replace("This data", "This lecture")
        
        return result
    
    def summarize_chunk(self, text: str) -> str:
        """Summarize a single chunk"""
        prompt = f"""Summarize this lecture section clearly and naturally. Focus on the actual content and ideas being discussed.

Section:
{text}

Summary (1-2 paragraphs):"""
        
        return self.llm.invoke(prompt).strip()
    
    def merge_summaries(self, chunk_summaries: list) -> str:
        """Merge chunk summaries into coherent detailed summary"""
        joined = "\n\n".join(chunk_summaries)
        
        prompt = f"""You are creating a detailed summary of a lecture by combining section summaries.

Write a well-structured summary with these sections:

**Overview** (1 paragraph)
- Main topic and purpose of the lecture
- Context and scope

**Key Concepts** (2-3 paragraphs)
- Main ideas, definitions, and explanations
- Important examples or comparisons
- Supporting details

**Takeaway** (1 paragraph)
- Main conclusions or practical implications
- Overall significance

Section summaries to combine:
{joined}

Write the complete detailed summary:"""
        
        result = self.llm.invoke(prompt).strip()
        
        # Clean up formatting artifacts
        result = result.replace("**Overview**", "Overview:")
        result = result.replace("**Key Concepts**", "\n\nKey Concepts:")
        result = result.replace("**Takeaway**", "\n\nTakeaway:")
        
        return result
    
    def summarize_transcript(self, transcript: str) -> Tuple[str, str]:
        """Generate both abstract and detailed summary"""
        print("🧠 Generating summaries...")
        
        # Clean the transcript first
        transcript = transcript.strip()
        
        # Generate abstract from full context
        print("  → Generating abstract...")
        abstract = self.generate_abstract(transcript)
        
        # Chunk and summarize for detailed version
        chunks = chunk_text(transcript, max_chars=3000, overlap=200)
        print(f"  → Processing {len(chunks)} chunks...")
        
        # Summarize each chunk
        chunk_summaries = []
        for i, chunk in enumerate(chunks):
            print(f"    • Chunk {i+1}/{len(chunks)}")
            summary = self.summarize_chunk(chunk)
            chunk_summaries.append(summary)
        
        # Merge into detailed summary
        print("  → Merging summaries...")
        detailed = self.merge_summaries(chunk_summaries)
        
        print("✅ Summaries generated")
        return abstract, detailed

summarization_service = SummarizationService()