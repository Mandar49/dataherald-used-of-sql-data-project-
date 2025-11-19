# dataherald/intelligence/intent/classifier.py
from dataherald.model.chat_model import ChatModel
from dataherald.sql_database.models.types import DatabaseConnection

class IntentClassifier:
    def __init__(self, system):
        self.system = system

    def classify(self, query: str, db_connection: DatabaseConnection) -> str:
        """
        Classifies the user's query into one of three categories:
        - 'sql': The user is asking for specific data.
        - 'business_reasoning': The user is asking for business advice or insights without a direct data request.
        - 'hybrid': The user is asking for data and business insights.
        """
        # Rule-based classification
        sql_keywords = ["show me", "what are", "list", "how many", "find", "get", "who are", "compare", "which"]
        business_keywords = ["why", "explain", "analyze", "what is the impact", "should we", "what if", "risk", "opportunity"]

        query_lower = query.lower()
        contains_sql = any(keyword in query_lower for keyword in sql_keywords)
        contains_business = any(keyword in query_lower for keyword in business_keywords)

        if contains_sql and contains_business:
            return "hybrid"
        elif contains_sql:
            return "sql"
        elif contains_business:
            return "business_reasoning"
        else:
            # Fallback to LLM-based classification for ambiguous queries
            return self.llm_classify(query, db_connection)

    def llm_classify(self, query: str, db_connection: DatabaseConnection) -> str:
        # Initialize the ChatModel
        model = ChatModel(self.system)
        llm = model.get_model(
            database_connection=db_connection,
            temperature=0,
        )

        # Create a prompt for the LLM
        prompt = f"""
        Given the user query, classify it into one of the following categories: 'sql', 'business_reasoning', or 'hybrid'.
        - 'sql': The user is asking for specific data.
        - 'business_reasoning': The user is asking for business advice or insights without a direct data request.
        - 'hybrid': The user is asking for data and business insights.

        Query: "{query}"
        Classification:
        """

        # Get the classification from the LLM
        response = llm.invoke(prompt)

        # Extract the classification from the response
        classification = response.strip().lower()

        if classification in ["sql", "business_reasoning", "hybrid"]:
            return classification
        else:
            return "hybrid"
