from .agent_base import AgentBase

class SanitizeDataValidationAgent(AgentBase):
    def __init__(self, max_retries, verbose=True):
        super().__init__(name="SanitizeDataValidation", max_retries=max_retries, verbose=verbose)

    def execute(self, original_data, sanitized_data):
        system_message = "You are an expert AI Assitant that validates sanitization of medical data by checking the removal of PHI."
        user_content = (
            "Given the original data and sanitized data, verify that all PHI (Protected Health Information) has been properly removed.\n "
            "Provide a brief analysis and rate the sanitize process on a scale of 1 to 5, with 5 being the highest.\n\n"
            f"Original Data: {original_data}\n"
            f"Sanitized Data: {sanitized_data}\n\n"
            "Validation:"
        )
        messages = [
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_content}
        ]
        validation = self.call_groq(messages, max_tokens=512)
        return validation