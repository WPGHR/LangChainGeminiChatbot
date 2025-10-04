# LangChain Gemini Chatbot with Streamlit

This project demonstrates a conversational AI chatbot built with LangChain, Google Gemini, and Streamlit. It features memory, the ability to search the web using Google Custom Search, and a user-friendly web interface.

## Features

*   **Conversational Memory:** The chatbot remembers past interactions within the session.
*   **Web Search Capability:** Utilizes Google Custom Search to fetch up-to-date information, answer factual questions, and provide external knowledge.
*   **Google Gemini Integration:** Powered by Google's Gemini-2.5-flash large language model.
*   **Streamlit UI:** An interactive and easy-to-use web interface for chatting.
*   **Clear Chat History:** A button to reset the conversation and the chatbot's memory.

## Architecture

The application is structured into several Python files:

*   `chatbot_app.py`: The main Streamlit application that handles the UI and user interaction.
*   `llm_service.py`: Contains the core logic for initializing the Google Gemini LLM, conversation memory, defining tools, and setting up the LangChain ReAct agent.
*   `tools.py`: Defines the custom web search tool using Google Custom Search.
*   `config.py`: Manages environment variables and API keys for secure access.

## Setup and Installation

### 1. Clone the Repository

First, clone this repository to your local machine:

```bash
git clone <repository_url>
cd <repository_name>

### 2. Create a Virtual Environment (Recommended)
Bash
python -m venv venv
source venv/bin/activate  # On Windows: `venv\Scripts\activate`

### 3. Install Dependencies

Install the required Python packages using pip:

Bash
pip install -r requirements.txt

### 4. Configure Environment Variables

Create a .env file in the root directory of your project (where chatbot_app.py is located) and add your API keys:

GEMINI_API_KEY="YOUR_GOOGLE_GEMINI_API_KEY"
GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY"
GOOGLE_CSE_ID="YOUR_GOOGLE_CUSTOM_SEARCH_ENGINE_ID"

### 5. Run the Streamlit Application

Once all dependencies are installed and environment variables are set, run the Streamlit app from your terminal:

Bash
streamlit run chatbot_app.py

This will open the chatbot in your web browser.

##Usage

Simply type your questions or prompts into the chat input box at the bottom of the page and press Enter.

The chatbot can:

Answer general knowledge questions.

Search the web for current information.

Remember previous statements you've made.

Sample Queries

"What is the capital of France?"

"Who won the last FIFA World Cup?"

"What is the weather like in Tokyo today?"

"Can you tell me about quantum computing?"

"Remember that I like pizza."

"What do I like to eat?"

"Search for the latest news on artificial intelligence."

Clearing Chat History

You can clear the entire conversation history and reset the chatbot's memory by clicking the "Clear Chat History" button in the sidebar.

## Project Structure
.
├── chatbot_app.py        # Streamlit UI application
├── llm_service.py        # LangChain LLM, agent, and memory setup
├── tools.py              # Custom Google Custom Search tool definition
├── config.py             # Environment variable loading
├── requirements.txt      # Python dependencies
└── .env                  # Environment variables (API keys, etc.)

## Troubleshooting

API Key Errors: Ensure all environment variables (GEMINI_API_KEY, GOOGLE_API_KEY, GOOGLE_CSE_ID) are correctly set in your .env file and that you've enabled the necessary APIs in your Google Cloud Project.

No Search Results: If web searches are failing, double-check your GOOGLE_CSE_ID and ensure your Custom Search Engine is configured correctly and linked to your GOOGLE_API_KEY.

Streamlit Port Issues: If Streamlit doesn't open, check your terminal for error messages regarding port conflicts.

## Contributing

Feel free to open issues or submit pull requests if you have suggestions or improvements!
