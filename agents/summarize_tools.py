from .agent_base import AgentBase

class SummarizeToolsAgent(AgentBase):
    def __init__(self, max_retries, verbose=True):
        super().__init__(name="SummarizeTool", max_retries=max_retries, verbose=verbose)

    def execute(self, text):
        messages = [
            {"role": "system", "content": "You are a helpful assistant that summarizes medical texts only."},
            {"role": "user", "content": f"Please summarize the following text:\n\n{text}\n\n Summary"}
        ]
        summary = self.call_groq(messages, max_tokens=300)
        return summary