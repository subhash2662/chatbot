import streamlit as st

from chatbot import get_ai_response

from database import (
    initialize_database,
    create_conversation,
    save_message,
    get_messages,
    get_all_conversations,
    delete_conversation,
    search_conversations,
)

# ---------------------------------------------------
# Initial Setup
# ---------------------------------------------------
initialize_database()

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide",
)

# ---------------------------------------------------
# Session State
# ---------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_conversation_id" not in st.session_state:
    st.session_state.current_conversation_id = None

# ---------------------------------------------------
# Helper Functions
# ---------------------------------------------------
def load_chat(conversation_id):
    """Load a conversation from the database."""
    st.session_state.current_conversation_id = conversation_id
    st.session_state.messages = get_messages(conversation_id)


def start_new_chat():
    """Start a new chat session."""
    st.session_state.current_conversation_id = None
    st.session_state.messages = []


# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------
with st.sidebar:

    st.title("🤖 AI Chatbot")
    st.caption("Powered by Subhash")

    st.divider()

    if st.button("➕ New Chat", use_container_width=True):
        start_new_chat()
        st.rerun()

    st.divider()

    search_query = st.text_input(
        "🔍 Search Conversations",
        placeholder="Search..."
    )

    if search_query:
        conversations = search_conversations(search_query)
    else:
        conversations = get_all_conversations()

    st.subheader("Recent Conversations")

    if not conversations:
        st.info("No conversations found.")

    else:

        for conversation in conversations:

            conversation_id = conversation[0]
            title = conversation[1]

            col1, col2 = st.columns([5, 1])

            with col1:

                if st.button(
                    title,
                    key=f"load_{conversation_id}",
                    use_container_width=True
                ):
                    load_chat(conversation_id)
                    st.rerun()

            with col2:

                if st.button(
                    "🗑",
                    key=f"delete_{conversation_id}"
                ):

                    delete_conversation(conversation_id)

                    if (
                        st.session_state.current_conversation_id
                        == conversation_id
                    ):
                        start_new_chat()

                    st.rerun()

# ---------------------------------------------------
# Main Page
# ---------------------------------------------------
st.title("🤖 AI Chatbot")

st.caption("Ask me anything!")

# ---------------------------------------------------
# Display Existing Messages
# ---------------------------------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------------------------------------------
# Chat Input
# ---------------------------------------------------
prompt = st.chat_input("Type your message...")

if prompt:

    # Create conversation only for the first message
    if st.session_state.current_conversation_id is None:

        conversation_id = create_conversation(prompt)

        st.session_state.current_conversation_id = conversation_id

    # Save user message
    save_message(
        st.session_state.current_conversation_id,
        "user",
        prompt
    )

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # ----- PART 2 CONTINUES HERE -----
        # ---------------------------------------------------
    # Generate AI Response
    # ---------------------------------------------------
    try:

        with st.spinner("🤖 Thinking..."):

            answer = get_ai_response(
                st.session_state.messages
            )

        # Save assistant message to database
        save_message(
            st.session_state.current_conversation_id,
            "assistant",
            answer
        )

        # Save assistant message in session
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        # Display assistant message
        with st.chat_message("assistant"):
            st.markdown(answer)

    except Exception as e:

        st.error(
            "An error occurred while generating the response."
        )

        with st.expander("Error Details"):
            st.code(str(e))

# ---------------------------------------------------
# Empty Chat Screen
# ---------------------------------------------------
if len(st.session_state.messages) == 0:

    st.markdown("---")

    st.markdown(
        """
        ## 👋 Welcome

        This chatbot is powered by **Subhash Groq Llama 3.3**.

        ### Features

        ✅ AI Conversations

        ✅ SQLite Chat History

        ✅ Search Conversations

        ✅ Delete Conversations

        ✅ Context Memory

        ### Get Started

        Type your first message below to begin chatting.
        """
    )