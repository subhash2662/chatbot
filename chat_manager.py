import streamlit as st

from chatbot import get_ai_response

from database import (
    create_conversation,
    save_message,
    get_messages,
    get_all_conversations,
    delete_conversation,
    search_conversations
)


def start_new_chat():
    """
    Start a new conversation.
    """

    st.session_state.messages = []
    st.session_state.current_conversation_id = None


def save_user_message(message):
    """
    Save user message.
    """

    if st.session_state.current_conversation_id is None:

        conversation_id = create_conversation(message)

        st.session_state.current_conversation_id = conversation_id

    save_message(
        st.session_state.current_conversation_id,
        "user",
        message
    )

    st.session_state.messages.append(
        {
            "role": "user",
            "content": message
        }
    )


def save_ai_message():
    """
    Generate AI response and save it.
    """

    answer = get_ai_response(
        st.session_state.messages
    )

    save_message(
        st.session_state.current_conversation_id,
        "assistant",
        answer
    )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    return answer


def get_conversations():
    """
    Return all conversations.
    """

    return get_all_conversations()


def load_conversation(conversation_id):
    """
    Load a conversation into session state.
    """

    st.session_state.current_conversation_id = conversation_id

    st.session_state.messages = get_messages(
        conversation_id
    )


def delete_chat(conversation_id):
    """
    Delete a conversation.
    """

    delete_conversation(conversation_id)

    if st.session_state.current_conversation_id == conversation_id:

        start_new_chat()


def search_chat(keyword):
    """
    Search conversations.
    """

    return search_conversations(keyword)