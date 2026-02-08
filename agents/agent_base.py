from dotenv import load_dotenv
from pydantic import BaseModel
from abc import ABC, abstractmethod
from loguru import logger
from groq import Groq
from openai import OpenAI
import os


load_dotenv()
class AgentBase(ABC):
    def __init__(self, name, max_retries=2, verbose=True):
        self.name = name
        self.max_retries = max_retries
        self.verbose = verbose
        self.groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    @abstractmethod
    def execute(self, *args, **kwargs):
        pass
    def call_groq(self, messages, temperature=0.7, max_tokens=150):
        retries = 0
        while retries < self.max_retries:
            try:
                if self.verbose:
                    logger.info(f"{self.name} sending message to Groq")
                    for msg in messages:
                        logger.debug(f"{msg['role']}: {msg['content']}")

                response = self.groq_client.chat.completions.create(
                    model="llama-3.3-70b-versatile",  # 🔥 fast + strong
                    messages=messages,
                    temperature=temperature,
                    max_tokens=max_tokens
                )

                reply = response.choices[0].message.content

                if self.verbose:
                    logger.info(f"{self.name} received response: {reply}")

                return reply

            except Exception as e:
                logger.error(
                    f"{self.name} Groq API call failed: {e}. "
                    f"Retrying ({retries+1}/{self.max_retries})..."
                )
                retries += 1

        raise Exception(f"{self.name} failed to get response from Groq after {self.max_retries} retries.")
        



    # def call_openai(self, messages, temperature=0.7, max_tokens=150):
    #     retries = 0
    #     while retries < self.max_retries:
    #         try:
    #             if self.verbose:
    #                 logger.info(f" {self.name}, sending message to OpenAI:")
    #                 for msg in messages:
    #                     logger.debug(f" {msg['role']}: {msg['content']}")
    #             response = openai.chat.completions.create(
    #                 model="gpt-4o",
    #                 messages=messages,
    #                 temperature=temperature,
    #                 max_tokens=max_tokens
    #             )

    #             reply =  response.choices[0].message.content
    #             if self.verbose:
    #                 logger.info(f" {self.name}, Received Response : {reply}")
    #             return reply
    #         except Exception as e:
    #             logger.error(f"{self.name} OpenAI API call failed: {e}. Retrying ({retries+1}/{self.max_retries})...")
    #             retries += 1
    #     raise Exception(f"{self.name} failed to get response form OpenAI  after {self.max_retries} retries.")


    

















# client = Groq()

# chat_completion = client.chat.completions.create(
#     messages=[
#         # Set an optional system message. This sets the behavior of the
#         # assistant and can be used to provide specific instructions for
#         # how it should behave throughout the conversation.
#         {
#             "role": "system",
#             "content": "You are a helpful assistant."
#         },
#         # Set a user message for the assistant to respond to.
#         {
#             "role": "user",
#             "content": "Explain the importance of fast language models",
#         }
#     ],

#     # The language model which will generate the completion.
#     model="llama-3.3-70b-versatile"
# )

# # Print the completion returned by the LLM.
# print(chat_completion.choices[0].message.content)
