# chatbot_app.py
import streamlit as st
from llm_service import chatbot_service
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

st.set_page_config(page_title="LangChain Gemini Chatbot", layout="centered")

def get_response(user_input: str) -> str:
    """
    Gets a response from the LangChain agent.
    """
    try:
        # The agent_executor takes a dictionary with 'input' and 'chat_history' (from memory)
        # Memory is automatically handled by the AgentExecutor
        response = chatbot_service.get_agent_executor().invoke({"input": user_input})
        return response['output'] # The output key contains the agent's final answer
    except Exception as e:
        logger.error(f"Error getting response from agent: {e}")
        return f"I apologize, but an error occurred: {e}. Please try again."

def display_chat_message(role: str, content: str):
    """
    Displays a chat message in Streamlit.
    """
    with st.chat_message(role):
        st.write(content)

# --- Streamlit UI ---
st.title("🤖 LangChain Gemini Chatbot")
st.markdown("""
Welcome to the LangChain Gemini Chatbot!
I can answer your questions, search the web for information, and remember our conversation.
""")

# Initialize chat history in session state if it doesn't exist
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display existing chat messages
for message in st.session_state.messages:
    display_chat_message(message["role"], message["content"])

# User input
if prompt := st.chat_input("Ask me anything..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    display_chat_message("user", prompt)

    with st.spinner("Thinking..."):
        # Get response from the chatbot service
        response = get_response(prompt)

        # Add assistant message to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
        display_chat_message("assistant", response)

st.sidebar.title("Configuration & Info")
st.sidebar.markdown("This chatbot uses Google Gemini (via LangChain) and Google Custom Search.")
st.sidebar.info(
    "**Required Environment Variables:**\n"
    "- `GEMINI_API_KEY`\n"
    "- `GOOGLE_API_KEY`\n"
    "- `GOOGLE_CSE_ID` (Custom Search Engine ID)"
)
st.sidebar.markdown(
    """
    **Sample Queries:**
    - "What is the capital of France?"
    - "Who won the last FIFA World Cup?" (Requires web search)
    - "What is the weather like in Tokyo today?" (Requires web search)
    - "Can you tell me about quantum computing?"
    - "Remember that I like pizza." (Tests memory)
    - "What do I like to eat?" (Tests memory recall)
    """
)

if st.sidebar.button("Clear Chat History"):
    st.session_state.messages = []
    chatbot_service._initialize_memory() # Reset the LangChain memory as well
    st.rerun()
    st.sidebar.success("Chat history cleared!")