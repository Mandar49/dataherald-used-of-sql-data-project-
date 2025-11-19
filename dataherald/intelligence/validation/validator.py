# dataherald/intelligence/validation/validator.py
import logging

logger = logging.getLogger(__name__)

class Validator:
    def __init__(self):
        pass

    def validate(self, sql_result: any) -> bool:
        """
        Validates the SQL result.
        Returns True if the result is valid and contains data.
        Returns False if the result is empty or indicates an error.
        """
        if sql_result is None:
            logger.info("Validation failed: SQL result is None.")
            return False

        # The SQLDatabase.run_sql method returns a tuple: (result, description)
        # We are interested in the first element.
        data, description = sql_result

        if isinstance(data, str) and "Error" in data:
            logger.warning(f"Validation failed due to SQL error: {data}")
            return False

        if isinstance(data, list) and not data:
            logger.info("Validation failed: SQL result is an empty list.")
            return False

        if not data:
            logger.info("Validation failed: SQL result is empty.")
            return False

        logger.info("Validation successful: SQL result contains data.")
        return True
