# import os
# from openai import OpenAI

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# def generate_answer(question: str, context: str):
#     prompt = f"""
# You are a helpful assistant.
# Answer the question ONLY using the context below.

# Context:
# {context}

# Question:
# {question}

# Answer:
# """

#     response = client.chat.completions.create(
#         model="gpt-3.5-turbo",
#         messages=[
#             {"role": "user", "content": prompt}
#         ],
#         temperature=0.2
#     )

#     return response.choices[0].message.content
def generate_answer(question, context_chunks):
    context = " ".join(context_chunks)

    if not context:
        return "No relevant information found in the document."

    return f"Based on the document, {context[:500]}..."
