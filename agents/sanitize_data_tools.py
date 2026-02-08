from .agent_base import AgentBase

class SanitizeDataTool(AgentBase):
    def __init__(self, max_retries, verbose=True):
        super().__init__(name="SanitizeDataTool", max_retries=max_retries, verbose=verbose)

    def execute(self, medical_data):
        messages = [
            {"role": "system", "content": "You are a helpful assistant that sanitized medical data by removing protected health Information(PHI)."},
            {"role": "user", "content": f"Please sanitize the following medical data by removing any protected health information (PHI):\n\n{medical_data}\n\n Sanitized Data:"}
        ]
        sanitized_data = self.call_groq(messages, max_tokens=300)
        return sanitized_data