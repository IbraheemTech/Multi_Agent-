from .summarize_tools import SummarizeToolsAgent
from .refine_agent import RefineAgent
from .write_article_tool import WriteArticleTool            
from .write_article_validatior_agent import WriteArticleValidatorAgent
from .summary_validator_agent import SummaryValidatorAgent
from .sanitize_data_validation_agent import SanitizeDataValidationAgent
from .sanitize_data_tools import SanitizeDataTool


class AgentManager:
    def __init__(self, max_retries=2, verbose=True):
        self.agents = { 
            "summarize":SummarizeToolsAgent(max_retries=max_retries, verbose=verbose),
            "WriteArticleTool": WriteArticleTool(max_retries=max_retries, verbose=verbose),
            "SanitizeDataToolsAgent": SanitizeDataTool(max_retries=max_retries, verbose=verbose),
            "summarize_validator": SummaryValidatorAgent(max_retries=max_retries, verbose=verbose),
            "WriteArticleValidatorAgent": WriteArticleValidatorAgent(max_retries=max_retries, verbose=verbose),
            "SanitizeDataValidationAgent": SanitizeDataValidationAgent(max_retries=max_retries, verbose=verbose),
            "RefineAgent": RefineAgent(max_retries=max_retries, verbose=verbose)
        }

    def get_agent(self, agent_name):
        agent = self.agents.get(agent_name)
        if not agent:
            raise ValueError(f"Agent {agent_name} not found.")
        return agent