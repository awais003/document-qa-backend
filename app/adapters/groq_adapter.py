

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.prompts import ChatPromptTemplate
from typing import Dict
from typing import List
from app.core.exceptions import AppError
from app.domain.ports.llm_port import LLMPort
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from app.schema.file_response import AnswerResponse
import logging

load_dotenv()

logger = logging.getLogger("app")


class GroqAdapter(LLMPort):

    def __init__(self):
        logger.info("init groq adapter")

        api_key = os.getenv("GROQ_API_KEY")
        self.model_name = os.getenv("LLM_MODEL_NAME")
        if not api_key or not self.model_name:
            raise AppError("API key or model not found!")

        self.llm = ChatGroq(
            api_key=api_key,
            model=self.model_name,
            temperature=0.2,
        ).with_structured_output(AnswerResponse)

    def generate(self, system_prompt: str, user_prompt: str, history: List[Dict[str, str]]) -> AnswerResponse:
        logger.info("inside llm generate method")

        prompt_template = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{user_prompt}")
        ])

        logger.info("prompt template generated")

        formatted_history = []
        for msg in history:
            role = "assistant" if msg['role'] == "ai" else "user"
            formatted_history.append((role, msg['content']))

        logger.info("history formatted")

        chain = prompt_template | self.llm 
        logger.info("starting groq chain")
        try:
            response = chain.invoke({"history": formatted_history, "user_prompt": user_prompt})
            logger.info(str(response))
            return response
        except Exception as e:
            raise AppError(str(e))
