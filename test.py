from database import *

initialize_database()

conversation_id = create_conversation(
    "Explain Python decorators in detail with examples"
)

print(get_all_conversations())