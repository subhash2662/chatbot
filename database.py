import sqlite3


DATABASE_NAME = "chat_history.db"


def create_connection():
    """
    Create and return a connection to the SQLite database.
    """

    connection = sqlite3.connect(DATABASE_NAME)

    # Enable foreign key constraints
    connection.execute("PRAGMA foreign_keys = ON")

    return connection
def initialize_database():
    """
    Create the required database tables if they don't exist.
    """

    connection = create_connection()
    cursor = connection.cursor()

    # Create Conversations Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create Messages Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (conversation_id)
                REFERENCES conversations(id)
                ON DELETE CASCADE
        )
    """)

    connection.commit()
    connection.close()

def create_conversation(first_message):
    """
    Create a new conversation using the user's first
    message as the conversation title.
    """

    title = first_message.strip()

    # Limit title length
    if len(title) > 50:
        title = title[:50] + "..."

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO conversations (title)
        VALUES (?)
    """, (title,))

    connection.commit()

    conversation_id = cursor.lastrowid

    connection.close()

    return conversation_id


def get_all_conversations():
    """
    Return all conversations ordered by newest first.
    """

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, title, created_at
        FROM conversations
        ORDER BY created_at DESC
    """)

    conversations = cursor.fetchall()

    connection.close()

    return conversations

def save_message(conversation_id, role, content):
    """
    Save a single message to the database.
    """

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO messages
        (conversation_id, role, content)
        VALUES (?, ?, ?)
    """, (conversation_id, role, content))

    connection.commit()
    connection.close()


def get_messages(conversation_id):
    """
    Return all messages for a conversation
    in Groq/Streamlit format.
    """

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT role, content
        FROM messages
        WHERE conversation_id = ?
        ORDER BY id ASC
    """, (conversation_id,))

    rows = cursor.fetchall()

    connection.close()

    messages = []

    for role, content in rows:
        messages.append(
            {
                "role": role,
                "content": content
            }
        )

    return messages

def get_conversation(conversation_id):
    """
    Return a single conversation.
    """

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, title, created_at
        FROM conversations
        WHERE id = ?
    """, (conversation_id,))

    conversation = cursor.fetchone()

    connection.close()

    return conversation

def delete_conversation(conversation_id):
    """
    Delete a conversation and all its messages.
    """

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM conversations
        WHERE id = ?
    """, (conversation_id,))

    connection.commit()
    connection.close()

def search_conversations(keyword):
    """
    Search conversations by title.
    """

    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, title, created_at
        FROM conversations
        WHERE title LIKE ?
        ORDER BY created_at DESC
    """, (f"%{keyword}%",))

    conversations = cursor.fetchall()

    connection.close()

    return conversations