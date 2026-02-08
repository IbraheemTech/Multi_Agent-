from .agent_base import AgentBase

class SummaryValidatorAgent(AgentBase):
    def __init__(self, max_retries, verbose=True):
        super().__init__(name="SummaryValidator", max_retries=max_retries, verbose=verbose)

    def execute(self, original_text, summary):
        system_message = "You are an expert AI Assitant that validates summary of medical texts."
        user_content = (
            "Given the original summary, verify that the summary accurately reflects the key points and is high quality.\n "
            "Provide a brief analysis and rate the summary on a scale of 1 to 5, with 5 being the highest.\n\n"
            f"Original Text: {original_text}\n"
            f"Summary: {summary}\n\n"
            "Validation:"
        )
        messages = [
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_content}
        ]
        validation = self.call_groq(messages, max_tokens=512)
        return validation