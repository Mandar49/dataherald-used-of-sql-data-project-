# dataherald/intelligence/reasoning/engine.py
import json
import logging
from dataherald.model.chat_model import ChatModel
from dataherald.sql_database.models.types import DatabaseConnection

logger = logging.getLogger(__name__)

class ReasoningEngine:
    def __init__(self, system):
        self.system = system
        self.model = ChatModel(self.system)

    def generate_insights(self, query: str, db_connection: DatabaseConnection, sql_result: any) -> dict:
        """
        Generates business insights based on the user's query and the SQL result.
        """
        llm = self.model.get_model(
            database_connection=db_connection,
            temperature=0.1, # More creative for insights
        )

        if sql_result:
            return self._reason_with_data(llm, query, sql_result)
        else:
            return self._reason_without_data(llm, query)

    def _reason_with_data(self, llm, query: str, sql_result: any) -> dict:
        """
        Generates insights when data is returned from the query.
        """
        prompt = f"""
        As an expert-level Business Intelligence consultant, your task is to analyze the following data and provide a comprehensive report for a non-technical executive.

        The user asked the following question: "{query}"

        The data returned is:
        ```
        {sql_result}
        ```

        Based on this, please perform the following steps and return your analysis as a JSON object with the keys "business_insight", "strategic_recommendations", and "risk_opportunity_scan".

        1.  **business_insight:**
            *   Interpret what these results MEAN in a business context.
            *   Reference the actual values from the data to support your interpretation.
            *   Use clear business terminology. Do NOT invent numbers or metrics.

        2.  **strategic_recommendations:**
            *   Based on the insights, identify the most relevant business framework (e.g., SWOT, Pareto, Growth-Vector, Cohort Analysis).
            *   Provide actionable, expert-level guidance using this framework.
            *   Do NOT invent metrics. Your recommendations must be derivable from the provided data and the user's original question.

        3.  **risk_opportunity_scan:**
            *   Detect any anomalies, significant trends, gaps, or patterns in the data.
            *   Briefly describe potential risks or opportunities these patterns suggest.
        """

        response_text = llm.invoke(prompt)

        try:
            return json.loads(response_text)
        except json.JSONDecodeError:
            logger.error(f"Failed to parse JSON response from LLM: {response_text}")
            return {
                "business_insight": "Could not parse analysis.",
                "strategic_recommendations": "Could not parse analysis.",
                "risk_opportunity_scan": "Could not parse analysis."
            }

    def _reason_without_data(self, llm, query: str) -> dict:
        """
        Generates insights when no data is returned from the query.
        """
        prompt = f"""
        As an expert-level Business Intelligence consultant, you were asked a question by a non-technical executive, but the corresponding database query returned no matching data.

        The user asked: "{query}"

        Your task is to provide a helpful and strategic response that acknowledges the lack of data and provides potential business context and forward-looking advice. Return your analysis as a JSON object with the keys "business_insight", "strategic_recommendations", and "risk_opportunity_scan".

        1.  **business_insight:**
            *   Clearly state that no data was found for the specific criteria.
            *   Provide 2-3 plausible, logic-based business explanations for why there might be no data.

        2.  **strategic_recommendations:**
            *   Based on the possible explanations, provide actionable guidance.

        3.  **risk_opportunity_scan:**
            *   From a risk perspective, what might the absence of this data imply?
            *   From an opportunity perspective, what could this gap mean?
        """

        response_text = llm.invoke(prompt)

        try:
            return json.loads(response_text)
        except json.JSONDecodeError:
            logger.error(f"Failed to parse JSON response from LLM: {response_text}")
            return {
                "business_insight": "Could not parse analysis.",
                "strategic_recommendations": "Could not parse analysis.",
                "risk_opportunity_scan": "Could not parse analysis."
            }
