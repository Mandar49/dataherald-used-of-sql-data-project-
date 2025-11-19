# dataherald/services/intelligence.py
from dataherald.intelligence.intent.classifier import IntentClassifier
from dataherald.intelligence.validation.validator import Validator
from dataherald.intelligence.reasoning.engine import ReasoningEngine
from dataherald.intelligence.formatting.formatter import Formatter
from dataherald.services.sql_generations import SQLGenerationService
from dataherald.api.types.requests import PromptSQLGenerationRequest
from dataherald.repositories.prompts import PromptRepository
from dataherald.repositories.database_connections import DatabaseConnectionRepository
from dataherald.config import System

class IntelligenceService:
    def __init__(self, system: System, storage):
        self.system = system
        self.storage = storage
        self.intent_classifier = IntentClassifier(system)
        self.validator = Validator()
        self.reasoning_engine = ReasoningEngine(system)
        self.formatter = Formatter()
        self.sql_generation_service = SQLGenerationService(system, storage)
        self.prompt_repository = PromptRepository(storage)
        self.db_connection_repository = DatabaseConnectionRepository(storage)

    def answer(self, prompt_request: dict) -> str:
        db_connection = self.db_connection_repository.find_by_id(prompt_request["db_connection_id"])
        if not db_connection:
            raise ValueError("Database connection not found")

        # 1. Classify intent
        intent = self.intent_classifier.classify(prompt_request["text"], db_connection)

        sql_result = None
        sql_query = ""

        # 2. Generate and execute SQL if needed
        if intent in ["hybrid", "sql"]:
            prompt = self.prompt_repository.insert({"text": prompt_request["text"], "db_connection_id": prompt_request["db_connection_id"]})
            sql_generation_request = PromptSQLGenerationRequest(**prompt_request)
            sql_generation = self.sql_generation_service.create(prompt.id, sql_generation_request)
            sql_query = sql_generation.sql

            if sql_query:
                sql_result, _ = self.sql_generation_service.execute(sql_generation.id)

        # 3. Validate result
        is_valid_result = self.validator.validate(sql_result)

        # 4. Generate business insights
        insights = self.reasoning_engine.generate_insights(
            prompt_request["text"],
            db_connection,
            sql_result[0] if is_valid_result else None,
        )

        # 5. Format the final response
        return self.formatter.format(
            sql_result[0] if is_valid_result else None, insights, sql_query
        )
