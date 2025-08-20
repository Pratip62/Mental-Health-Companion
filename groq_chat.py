from groq import Groq

# Initialize the client using the environment variable
client = Groq()

def get_groq_response(user_message: str) -> str:
    """
    Sends a message to Groq LLM and returns the assistant's reply.
    """
    chat_completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # You can change to another model
        messages=[
            {"role": "system", "content": "You are a compassionate mental health support assistant."},
            {"role": "user", "content": user_message},
        ]
    )

    return chat_completion.choices[0].message["content"]
