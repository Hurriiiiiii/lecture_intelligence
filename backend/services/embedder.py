from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from backend.config import settings
from backend.utils.chunking import chunk_text
from typing import List

class EmbeddingService:
    def __init__(self):
        print(f"Loading embedding model: {settings.EMBED_MODEL}")
        self.embeddings = OllamaEmbeddings(model=settings.EMBED_MODEL)
        print("✅ Embedding model loaded")
    
    def create_vectorstore(self, lecture_id: int, transcript: str) -> Chroma:
        """Create vector store from transcript"""
        chunks = chunk_text(transcript, max_chars=800, overlap=100)
        
        persist_dir = str(settings.BASE_DIR / "chroma" / f"lecture_{lecture_id}")
        
        vectorstore = Chroma.from_texts(
            texts=chunks,
            embedding=self.embeddings,
            persist_directory=persist_dir,
            collection_name=f"lecture_{lecture_id}"
        )
        
        print(f"✅ Created vectorstore with {len(chunks)} chunks")
        return vectorstore
    
    def load_vectorstore(self, lecture_id: int) -> Chroma:
        """Load existing vectorstore"""
        persist_dir = str(settings.BASE_DIR / "chroma" / f"lecture_{lecture_id}")
        
        return Chroma(
            persist_directory=persist_dir,
            embedding_function=self.embeddings,
            collection_name=f"lecture_{lecture_id}"
        )
    
    def query(self, lecture_id: int, question: str, k: int = 3) -> str:
        """Query vectorstore and generate answer"""
        vectorstore = self.load_vectorstore(lecture_id)
        retriever = vectorstore.as_retriever(search_kwargs={"k": k})
        
        docs = retriever.invoke(question)
        context = "\n\n".join([doc.page_content for doc in docs])
        
        # Use LLM to answer
        from backend.services.summarizer import summarization_service
        prompt = f"""Use the following lecture excerpts to answer the question.

Context:
{context}

Question: {question}

Answer:"""
        
        answer = summarization_service.llm.invoke(prompt)
        return answer.strip()

embedding_service = EmbeddingService()