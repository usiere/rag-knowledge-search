from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from models.schemas import SourceDocument
from config import settings


SYSTEM_PROMPT = """You are a research assistant that answers questions based on provided source documents.

Rules:
- Only use information from the provided sources to answer the question.
- If the sources don't contain enough information, say so clearly.
- Cite sources by their title when making specific claims.
- Keep answers concise but comprehensive.
- Use an academic but accessible tone."""

ANSWER_PROMPT = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        (
            "human",
            """Based on the following sources, answer the question.

Sources:
{context}

Question: {query}

Answer:""",
        ),
    ]
)


class GeneratorService:
    def __init__(self):
        self.llm = ChatOpenAI(
            model=settings.LLM_MODEL,
            openai_api_key=settings.OPENAI_API_KEY,
            temperature=0.2,
        )
        self.chain = ANSWER_PROMPT | self.llm

    def generate_answer(self, query: str, sources: list[SourceDocument]) -> str:
        """Generate a RAG answer from retrieved sources."""
        if not sources:
            return "No relevant documents found for this query. Please try rephrasing or broadening your search."

        context = "\n\n".join(
            [
                f"[{s.title}] (relevance: {s.score})\n{s.chunk}"
                for s in sources
            ]
        )

        response = self.chain.invoke({"context": context, "query": query})
        return response.content


generator_service = GeneratorService()
