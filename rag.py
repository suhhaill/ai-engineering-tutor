import os

import chromadb
from dotenv import load_dotenv
from openai import OpenAI
from sentence_transformers import SentenceTransformer


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError(
        "OPENROUTER_API_KEY was not found. "
        "Please check your .env file."
    )


# ============================================================
# CONNECT TO OPENROUTER
# ============================================================

client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)


# ============================================================
# CONNECT TO LOCAL CHROMADB
# ============================================================

try:

    db = chromadb.PersistentClient(
        path="./chroma_db"
    )

    collection = db.get_collection(
        name="electronics"
    )

except Exception as e:

    raise RuntimeError(
        "Could not connect to the ChromaDB collection. "
        "Please run vector_db.py first.\n\n"
        f"Error: {e}"
    )


# ============================================================
# LOAD LOCAL EMBEDDING MODEL
# ============================================================

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# ============================================================
# RAG FUNCTION
# ============================================================

def ask_tutor(question):

    try:

        # ----------------------------------------------------
        # 1. Check question
        # ----------------------------------------------------

        if not question or not question.strip():

            return (
                "Please enter an electronics question.",
                []
            )

        question = question.strip()


        # ----------------------------------------------------
        # 2. Convert question to embedding
        # ----------------------------------------------------

        question_embedding = model.encode(
            question
        ).tolist()


        # ----------------------------------------------------
        # 3. Retrieve relevant chunks from ChromaDB
        # ----------------------------------------------------

        results = collection.query(
            query_embeddings=[question_embedding],
            n_results=2
        )


        # ----------------------------------------------------
        # 4. Check retrieval result
        # ----------------------------------------------------

        if (
            not results
            or "documents" not in results
            or not results["documents"]
            or not results["documents"][0]
        ):

            return (
                "The provided document does not contain "
                "enough information.",
                []
            )


        # ----------------------------------------------------
        # 5. Get retrieved chunks
        # ----------------------------------------------------

        retrieved_chunks = results["documents"][0]


        # ----------------------------------------------------
        # 6. Combine retrieved chunks
        # ----------------------------------------------------

        context = "\n\n".join(
            retrieved_chunks
        )


        # ----------------------------------------------------
        # 7. Create RAG prompt
        # ----------------------------------------------------

        prompt = f"""
You are an electronics engineering tutor.

Answer the user's question using ONLY the
provided context.

IMPORTANT RULES:

1. Do not use outside knowledge.
2. Do not invent information.
3. If the context does not contain enough
   information to answer the question, say:

"The provided document does not contain enough information."

4. Keep the explanation technically accurate.
5. Explain concepts clearly for an engineering student.
6. Use bullet points when useful.
7. Do not answer unrelated questions using general knowledge.

---------------- CONTEXT ----------------

{context}

---------------- QUESTION ----------------

{question}

-------------------------------------------

Give the best possible answer using ONLY
the provided context.
"""


        # ----------------------------------------------------
        # 8. Send prompt to OpenRouter
        # ----------------------------------------------------

        response = client.chat.completions.create(

            model="openrouter/free",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            extra_body={
                "provider": {
                    "allow_fallbacks": True
                }
            }
        )


        # ----------------------------------------------------
        # 9. Extract answer
        # ----------------------------------------------------

        answer = response.choices[0].message.content


        # ----------------------------------------------------
        # 10. Check answer
        # ----------------------------------------------------

        if not answer:

            return (
                "The AI model did not return an answer.",
                retrieved_chunks
            )


        # ----------------------------------------------------
        # 11. Return answer + sources
        # ----------------------------------------------------

        return answer, retrieved_chunks


    # ========================================================
    # ERROR HANDLING
    # ========================================================

    except Exception as e:

        error_message = (
            "An error occurred while processing your question.\n\n"
            f"Error: {e}"
        )

        return error_message, []