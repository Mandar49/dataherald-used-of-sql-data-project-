# dataherald/intelligence/formatting/formatter.py
import pandas as pd

class Formatter:
    def __init__(self):
        pass

    def format(self, sql_result: any, insights: dict, sql_query: str) -> str:
        """
        Assembles the final response in the specified deterministic format.
        """

        # Format the SQL result into a clean table or a "No data" message.
        if sql_result:
            try:
                df = pd.DataFrame(sql_result)
                sql_result_str = df.to_string(index=False)
            except Exception:
                sql_result_str = str(sql_result)
        else:
            sql_result_str = "No matching data found"

        # Ensure insights are bulleted and clean.
        business_insight = self._format_insight(insights.get("business_insight", "No insight generated."))
        strategic_recommendations = self._format_insight(insights.get("strategic_recommendations", "No recommendations generated."))
        risk_opportunity_scan = self._format_insight(insights.get("risk_opportunity_scan", "No risks or opportunities identified."))

        return f"""
────────────────────────────────────────
🔍 SQL RESULT
────────────────────────────────────────
{sql_result_str}

────────────────────────────────────────
📊 BUSINESS INSIGHT
────────────────────────────────────────
{business_insight}

────────────────────────────────────────
🧩 STRATEGIC RECOMMENDATIONS
────────────────────────────────────────
{strategic_recommendations}

────────────────────────────────────────
🛡️ RISK & OPPORTUNITY SCAN
────────────────────────────────────────
{risk_opportunity_scan}

────────────────────────────────────────
📥 SQL QUERY EXECUTED
────────────────────────────────────────
{sql_query}
"""

    def _format_insight(self, text: str) -> str:
        """
        Ensures the insight text is formatted as a bulleted list.
        """
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        # Add a bullet point if the line doesn't already start with one.
        formatted_lines = [f"• {line}" if not line.startswith("•") else line for line in lines]
        return "\n".join(formatted_lines) if formatted_lines else "• No specific points generated."
