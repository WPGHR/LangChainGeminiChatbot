# tools.py

from langchain.tools import StructuredTool
from googleapiclient.discovery import build
import logging
from config import GOOGLE_API_KEY, GOOGLE_CSE_ID
from langchain.pydantic_v1 import BaseModel, Field
import json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Define the input schema for the search_web tool
class SearchWebInput(BaseModel):
    """Input for search_web tool."""
    query: str = Field(description="The search query string for the web search.")

# Initialize the Google Custom Search service
service = build("customsearch", "v1", developerKey=GOOGLE_API_KEY)

class CustomSearchTool:
    """
    A custom tool for performing Google Custom Search.
    """

    def __init__(self, api_key: str, cse_id: str):
        self.service = build("customsearch", "v1", developerKey=api_key)
        self.cse_id = cse_id

    def _search_web_func(self, query: str) -> str:
        """
        Performs a web search using Google Custom Search and returns the top results.
        
        Args:
            query (str): The search query string.
            
        Returns:
            str: A summary of the top search results.
        """
        try:
            logger.info(f"Performing web search for query: '{query}'")
            
            # Handle potential JSON string input (fallback for parsing issues)
            parsed_query = query
            if isinstance(query, str) and query.strip().startswith('{') and query.strip().endswith('}'):
                try:
                    json_data = json.loads(query)
                    if "query" in json_data and isinstance(json_data["query"], str):
                        parsed_query = json_data["query"]
                        logger.info(f"Extracted actual search query: '{parsed_query}'")
                except (json.JSONDecodeError, KeyError):
                    logger.warning(f"Could not decode query as JSON, using original: '{query}'")
            
            res = self.service.cse().list(q=parsed_query, cx=self.cse_id, num=3).execute()
            items = res.get('items', [])
            
            if not items:
                logger.warning(f"No search results found for query: '{parsed_query}'")
                return "No relevant search results found."
            
            results_summary = []
            for item in items:
                results_summary.append(
                    f"Title: {item.get('title')}\n"
                    f"Link: {item.get('link')}\n"
                    f"Snippet: {item.get('snippet')}\n---"
                )
            
            logger.info(f"Search completed. Found {len(items)} results for query: '{parsed_query}'")
            return "\n".join(results_summary)
            
        except Exception as e:
            logger.error(f"Error during web search for query '{query}': {e}")
            return f"An error occurred while performing the web search: {e}"

# Initialize the tool instance
custom_search_tool_instance = CustomSearchTool(
    api_key=GOOGLE_API_KEY,
    cse_id=GOOGLE_CSE_ID
)

# Create the StructuredTool properly
search_tool = StructuredTool.from_function(
    func=custom_search_tool_instance._search_web_func,
    name="search_web",
    description="Performs a web search using Google Custom Search and returns the top results. Useful for getting up-to-date information, facts, or answering questions that require external knowledge.",
    args_schema=SearchWebInput
)