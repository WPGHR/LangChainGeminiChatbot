# llm_service.py

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferWindowMemory
from langchain_core.runnables import Runnable
import logging
from typing import List, Union
from config import GEMINI_API_KEY
from tools import search_tool  # Import the custom search tool
from langchain.pydantic_v1 import BaseModel, Field
from langchain.tools import StructuredTool

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Define the input schema for the search_web tool using Pydantic
class SearchWebInput(BaseModel):
    """Input for search_web tool."""
    query: str = Field(description="The search query string for the web search.")

# Re-define search_tool with a structured input schema for better parsing guidance
search_web_tool_with_schema = StructuredTool.from_function(
    func=search_tool,  # This is your original search_web function from tools.py
    name="search_web",
    description="Performs a web search using Google Custom Search and returns the top results. Useful for getting up-to-date information, facts, or answering questions that require external knowledge.",
    args_schema=SearchWebInput  # Link the Pydantic schema here
)

class ChatbotService:
    """
    Manages the LLM, memory, tools, and agent for the chatbot.
    """
    def __init__(self):
        self.llm = self._initialize_llm()
        self.memory = self._initialize_memory()
        # Use the structured tool here
        self.tools = self._initialize_tools()
        self.agent_executor = self._initialize_agent()
        logger.info("ChatbotService initialized.")

    def _initialize_llm(self):
        """Initializes the Google Gemini LLM."""
        logger.info("Initializing Google Gemini LLM...")
        try:
            llm = ChatGoogleGenerativeAI(
                model="gemini-2.5-flash", 
                google_api_key=GEMINI_API_KEY, 
                temperature=0.7
            )
            logger.info("Gemini LLM initialized successfully.")
            return llm
        except Exception as e:
            logger.error(f"Failed to initialize Gemini LLM: {e}")
            raise

    def _initialize_memory(self):
        """Initializes conversation memory."""
        logger.info("Initializing conversation memory (ConversationBufferWindowMemory).")
        return ConversationBufferWindowMemory(
            k=5, 
            memory_key="chat_history", 
            return_messages=True
        )

    def _initialize_tools(self):
        """Defines the tools available to the agent."""
        logger.info("Initializing tools: Google Custom Search.")
        # Use the tool with structured input
        return [search_web_tool_with_schema]

    def _initialize_agent(self):
        """Creates and initializes the LangChain agent."""
        logger.info("Initializing LangChain ReAct agent.")
        
        tools_description = "\n".join([
            f"{tool.name}: {tool.description} Args: {tool.args}" 
            for tool in self.tools
        ])
        tool_names = ", ".join([tool.name for tool in self.tools])

        template = """
You are a helpful and knowledgeable AI assistant. You can answer questions, provide information,
and engage in conversations. You have access to the following tools:

{tools}

You must ALWAYS use the following response format.
Think step-by-step before deciding whether to use a tool or provide a final answer.

Thought: Do I need to use a tool?
(If yes, describe why and what tool you will use. Then output your Action and Action Input.)
(If no, describe why you can answer directly. Then output your Final Answer.)

Here are the two possible output formats:

1. To use a tool:
Action: tool_name # The tool_name must be one of {tool_names}. E.g., 'search_web'
Action Input: {{"query": "YOUR_QUERY_GOES_HERE_AS_A_QUOTED_STRING"}} # IMPORTANT: Action Input MUST be a valid JSON string with the 'query' key.

2. To provide a final answer (only when you have conclusively finished your task):
Final Answer: [Your ultimate, concise answer to the user]

It is critically important to start your final response with "Final Answer:".
Do not add any other text before or after "Final Answer:".

Begin!

Previous conversation:
{chat_history}

New input: {input}

{agent_scratchpad}
"""

        prompt = PromptTemplate.from_template(template)
        agent = create_react_agent(self.llm, self.tools, prompt)
        
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True,
            handle_parsing_errors=True,  # Keep this as True; it's designed to help.
            max_iterations=10
        )

        logger.info("LangChain agent initialized successfully.")
        return agent_executor

    def get_agent_executor(self) -> Runnable:
        """Returns the initialized agent executor."""
        return self.agent_executor

# Instantiate the service (can be done once when the app starts)
chatbot_service = ChatbotService()