
import ollama


def generate_response(question, context):

    prompt = f"""
    You are an intelligent Drone Security Analyst.

    Answer the user's question using ONLY the
    drone monitoring information provided below.

    Do not invent events, objects, locations or alerts.

    If the information is insufficient, clearly say so.

    DRONE MONITORING DATA:
    {context}

    USER QUESTION:
    {question}

    Provide a clear and concise security analysis.
    """

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]
