# dataherald/tests/intelligence/test_reasoning_engine.py
import unittest
import json
from unittest.mock import MagicMock, patch
from dataherald.intelligence.reasoning.engine import ReasoningEngine

class TestReasoningEngine(unittest.TestCase):
    def setUp(self):
        self.system = MagicMock()
        self.engine = ReasoningEngine(self.system)
        self.db_connection = MagicMock()

    @patch('dataherald.model.chat_model.ChatModel.get_model')
    def test_reason_with_data(self, mock_get_model):
        mock_llm = MagicMock()
        mock_response = {
            "business_insight": "Sales are up by 20%.",
            "strategic_recommendations": "Double down on marketing.",
            "risk_opportunity_scan": "We are market leaders."
        }
        mock_llm.invoke.return_value = json.dumps(mock_response)
        mock_get_model.return_value = mock_llm

        query = "Show me sales"
        sql_result = ([{"sales": 1200}], {})
        insights = self.engine.generate_insights(query, self.db_connection, sql_result)

        self.assertEqual(insights["business_insight"], "Sales are up by 20%.")
        self.assertEqual(insights["strategic_recommendations"], "Double down on marketing.")
        self.assertEqual(insights["risk_opportunity_scan"], "We are market leaders.")

    @patch('dataherald.model.chat_model.ChatModel.get_model')
    def test_reason_without_data(self, mock_get_model):
        mock_llm = MagicMock()
        mock_response = {
            "business_insight": "No data was found.",
            "strategic_recommendations": "We should investigate data collection.",
            "risk_opportunity_scan": "We risk making uninformed decisions."
        }
        mock_llm.invoke.return_value = json.dumps(mock_response)
        mock_get_model.return_value = mock_llm

        query = "Show me sales for new product"
        sql_result = None
        insights = self.engine.generate_insights(query, self.db_connection, sql_result)

        self.assertEqual(insights["business_insight"], "No data was found.")
        self.assertEqual(insights["strategic_recommendations"], "We should investigate data collection.")
        self.assertEqual(insights["risk_opportunity_scan"], "We risk making uninformed decisions.")

if __name__ == '__main__':
    unittest.main()
