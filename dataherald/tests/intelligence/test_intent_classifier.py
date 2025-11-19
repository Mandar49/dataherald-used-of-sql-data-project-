# dataherald/tests/intelligence/test_intent_classifier.py
import unittest
from unittest.mock import MagicMock
from dataherald.intelligence.intent.classifier import IntentClassifier

class TestIntentClassifier(unittest.TestCase):
    def setUp(self):
        self.system = MagicMock()
        self.classifier = IntentClassifier(self.system)
        self.db_connection = MagicMock()

    def test_classify_sql(self):
        query = "Show me the total sales for last month"
        intent = self.classifier.classify(query, self.db_connection)
        self.assertEqual(intent, "sql")

    def test_classify_business_reasoning(self):
        query = "Why are our sales declining in the West region?"
        intent = self.classifier.classify(query, self.db_connection)
        self.assertEqual(intent, "business_reasoning")

    def test_classify_hybrid(self):
        query = "Show me the top 5 products by sales and explain why they are performing well"
        intent = self.classifier.classify(query, self.db_connection)
        self.assertEqual(intent, "hybrid")

    def test_classify_fallback(self):
        # This query doesn't contain any of our keywords, so it should fallback to the LLM.
        query = "Tell me about our product performance"
        # Mock the LLM response
        self.classifier.llm_classify = MagicMock(return_value="hybrid")
        intent = self.classifier.classify(query, self.db_connection)
        self.assertEqual(intent, "hybrid")
        self.classifier.llm_classify.assert_called_once_with(query, self.db_connection)

if __name__ == '__main__':
    unittest.main()
