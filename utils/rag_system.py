"""
RAG (Retrieval-Augmented Generation) System
Implements context engineering through external knowledge base integration
"""
import os
from typing import List, Dict, Any
import json

class SimpleRAG:
    """
    Simplified RAG system for demonstration
    In production, would use vector databases like FAISS, Chroma, or Neo4j
    """
    
    def __init__(self, knowledge_base_path: str = "./data/knowledge_base.json"):
        self.knowledge_base_path = knowledge_base_path
        self.knowledge_base = self._load_knowledge_base()
    
    def _load_knowledge_base(self) -> List[Dict[str, Any]]:
        """Load knowledge base from file"""
        if os.path.exists(self.knowledge_base_path):
            with open(self.knowledge_base_path, 'r') as f:
                return json.load(f)
        return []
    
    def add_document(self, title: str, content: str, metadata: Dict[str, Any] = None):
        """
        Add a document to the knowledge base
        
        Args:
            title: Document title
            content: Document content
            metadata: Optional metadata
        """
        document = {
            "title": title,
            "content": content,
            "metadata": metadata or {}
        }
        self.knowledge_base.append(document)
        self._save_knowledge_base()
    
    def _save_knowledge_base(self):
        """Save knowledge base to file"""
        os.makedirs(os.path.dirname(self.knowledge_base_path), exist_ok=True)
        with open(self.knowledge_base_path, 'w') as f:
            json.dump(self.knowledge_base, f, indent=2)
    
    def retrieve(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Retrieve relevant documents based on query
        
        In production, this would use vector embeddings and similarity search.
        For demonstration, using simple keyword matching.
        
        Args:
            query: Search query
            top_k: Number of documents to retrieve
            
        Returns:
            List of relevant documents
        """
        query_lower = query.lower()
        scored_docs = []
        
        for doc in self.knowledge_base:
            # Simple scoring based on keyword matches
            content_lower = doc['content'].lower()
            title_lower = doc['title'].lower()
            
            score = 0
            for word in query_lower.split():
                if len(word) > 3:  # Only consider words longer than 3 chars
                    score += content_lower.count(word) * 2
                    score += title_lower.count(word) * 5
            
            if score > 0:
                scored_docs.append((score, doc))
        
        # Sort by score and return top_k
        scored_docs.sort(reverse=True, key=lambda x: x[0])
        return [doc for score, doc in scored_docs[:top_k]]
    
    def format_context(self, retrieved_docs: List[Dict[str, Any]]) -> str:
        """
        Format retrieved documents as context for LLM
        
        Args:
            retrieved_docs: List of retrieved documents
            
        Returns:
            Formatted context string
        """
        if not retrieved_docs:
            return ""
        
        context = "Relevant Context from Knowledge Base:\n\n"
        for i, doc in enumerate(retrieved_docs, 1):
            context += f"[Document {i}: {doc['title']}]\n"
            context += f"{doc['content']}\n\n"
        
        context += "Use this context to inform your response.\n"
        return context
    
    def retrieve_and_format(self, query: str, top_k: int = 3) -> str:
        """
        Convenience method to retrieve and format in one call
        
        Args:
            query: Search query
            top_k: Number of documents to retrieve
            
        Returns:
            Formatted context string
        """
        docs = self.retrieve(query, top_k)
        return self.format_context(docs)


class VectorRAG:
    """
    Production-ready RAG system using vector embeddings
    Requires additional dependencies: sentence-transformers, faiss-cpu
    
    This is a placeholder showing the structure - would need full implementation
    """
    
    def __init__(self, embedding_model: str = "all-MiniLM-L6-v2"):
        """
        Initialize vector-based RAG system
        
        Args:
            embedding_model: Name of the sentence transformer model
        """
        self.embedding_model = embedding_model
        # In production:
        # self.embedder = SentenceTransformer(embedding_model)
        # self.index = faiss.IndexFlatL2(dimension)
        # self.documents = []
    
    def add_documents(self, documents: List[str]):
        """
        Add documents and create vector embeddings
        
        Args:
            documents: List of documents to add
        """
        # In production:
        # embeddings = self.embedder.encode(documents)
        # self.index.add(embeddings)
        # self.documents.extend(documents)
        pass
    
    def semantic_search(self, query: str, top_k: int = 5) -> List[str]:
        """
        Perform semantic search using vector similarity
        
        Args:
            query: Search query
            top_k: Number of results to return
            
        Returns:
            List of relevant documents
        """
        # In production:
        # query_embedding = self.embedder.encode([query])
        # distances, indices = self.index.search(query_embedding, top_k)
        # return [self.documents[i] for i in indices[0]]
        pass


# Example usage and knowledge base initialization
def initialize_sample_knowledge_base():
    """Initialize a sample knowledge base with project standards"""
    rag = SimpleRAG()
    
    # Add coding standards
    rag.add_document(
        title="Python Coding Standards",
        content="""
        Python Coding Standards:
        1. Follow PEP 8 style guide
        2. Use type hints for function parameters and return values
        3. Write docstrings for all functions and classes (Google style)
        4. Maximum line length: 100 characters
        5. Use meaningful variable names (avoid single letters except in loops)
        6. Implement proper error handling with specific exceptions
        7. Write unit tests for all functions
        8. Use logging instead of print statements
        9. Follow SOLID principles
        10. Document complex algorithms with inline comments
        """,
        metadata={"category": "coding_standards", "language": "Python"}
    )
    
    # Add project structure guidelines
    rag.add_document(
        title="Project Structure Guidelines",
        content="""
        Standard Project Structure:
        - src/: Source code
        - tests/: Test files
        - docs/: Documentation
        - config/: Configuration files
        - data/: Data files
        - scripts/: Utility scripts
        - requirements.txt: Dependencies
        - README.md: Project overview
        - .gitignore: Git ignore rules
        
        Each module should have __init__.py
        Tests should mirror source structure
        Configuration should be externalized
        """,
        metadata={"category": "project_structure"}
    )
    
    # Add API design principles
    rag.add_document(
        title="REST API Design Principles",
        content="""
        REST API Best Practices:
        1. Use nouns for resource names (not verbs)
        2. Use HTTP methods correctly (GET, POST, PUT, DELETE, PATCH)
        3. Use plural nouns for collections (/users, /products)
        4. Implement proper status codes (200, 201, 400, 404, 500)
        5. Version your API (/api/v1/...)
        6. Use pagination for large collections
        7. Implement proper error messages with error codes
        8. Use HTTPS for all endpoints
        9. Implement authentication and authorization
        10. Document with OpenAPI/Swagger
        """,
        metadata={"category": "api_design"}
    )
    
    # Add testing guidelines
    rag.add_document(
        title="Testing Guidelines",
        content="""
        Testing Best Practices:
        1. Follow AAA pattern: Arrange, Act, Assert
        2. One assertion per test (when possible)
        3. Test names should describe what is being tested
        4. Mock external dependencies
        5. Test edge cases and boundary conditions
        6. Maintain at least 80% code coverage
        7. Write integration tests for critical paths
        8. Use fixtures for test data
        9. Keep tests independent and isolated
        10. Run tests automatically in CI/CD
        """,
        metadata={"category": "testing"}
    )
    
    return rag


if __name__ == "__main__":
    # Initialize sample knowledge base
    rag = initialize_sample_knowledge_base()
    
    # Example retrieval
    context = rag.retrieve_and_format("How should I structure my API?")
    print(context)
