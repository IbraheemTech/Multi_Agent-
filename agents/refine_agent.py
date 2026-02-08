from .agent_base import AgentBase

class RefineAgent(AgentBase):
    def __init__(self, max_retries, verbose=True):
        super().__init__(name="RefineAgent", max_retries=max_retries, verbose=verbose)

    def execute(self, text):
        messages = [
            {"role": "system",
             "content": [
                 {
                     "type": "text",
                     "text": "You are an expert editor who proofreads and enhances articles for clarity, coherence, and academic quality."
                 }
             ] 
            },
            {
                "role": "user",
              "content": [
                  {
                      'type': 'text',
                      'text': ("Please refine the following article to improve its language clarity, coherence, and overall quality while maintaining an academic tone:\n\n{text}\n\nRefined Article:")
                  }
              ]
            }
        ]
        refined_article = self.call_groq(messages,temperature = 0.3, max_tokens=1024)
        return refined_article