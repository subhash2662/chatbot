from config import client


def get_ai_response(messages):
    """
    Sends the conversation history to the AI model
    and returns the assistant's response.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0.7,
        max_tokens=1024,
    )

    return response.choices[0].message.content