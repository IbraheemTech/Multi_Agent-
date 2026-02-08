from .agent_base import AgentBase

class WriteArticleValidatorAgent(AgentBase):
    def __init__(self, max_retries, verbose=True):
        super().__init__(name="WriteArticleValidator", max_retries=max_retries, verbose=verbose)

    def execute(self, topic, article):
        system_message = "You are an expert AI Assitant that validates research articles."
        user_content = (
            "Given the topic and article, asses whether the article is comprehensivly covers the topic and follows academic writing standards.\n "
            "Provide a brief analysis and rate the article on a scale of 1 to 5, with 5 being the highest.\n\n"
            f"Topic: {topic}.\n"
            f"Article: \n{article}.\n\n"
            "Validation:"
        )
        messages = [
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_content}
        ]
        validation = self.call_groq(messages, max_tokens=512)
        return validation