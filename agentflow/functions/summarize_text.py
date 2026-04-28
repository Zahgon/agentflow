"""
This module contains a class for summarizing text.
"""

import os
from typing import Dict, List, Tuple

import openai

from agentflow.function import BaseFunction
from agentflow.llm import LLM, Settings
from agentflow.output import Output


class SummarizeText(BaseFunction):
    """
    This class inherits from the BaseFunction class. It defines a function for summarizing text.
    """

    def __init__(self, output: Output):
        """
        Initializes the SummarizeText object.
        """
        pass

    def get_definition(self) -> dict:
        """
        Returns a dictionary that defines the function. It includes the function's name, description, and parameters.

        :return: A dictionary that defines the function.
        :rtype: dict
        """
        pass

    def execute(self, text_to_summarize: str, instructions: str | None = None) -> str:
        """
        Summarizes text.

        :param text_to_summarize: The text to summarize.
        :type text_to_summarize: str
        :param instructions: Optional instructions for summarizing the text. Defaults to default instructions.
        :type instructions: str
        :return: The summary of the text.
        :rtype: str
        """
        pass

    def _truncate_text(self, text: str) -> str:
        """
        Truncates text.

        :param text: The text to truncate.
        :type text: str
        :return: The truncated text.
        :rtype: str
        """
        pass

    def _prepare_messages(
        self, truncated_text: str, instructions: str
    ) -> List[Dict[str, str]]:
        """
        Prepares messages for the language model.

        :param truncated_text: The text to summarize.
        :type truncated_text: str
        :param instructions: Instructions for summarizing the text.
        :type instructions: str
        :return: The messages for the language model.
        :rtype: list[dict[str, str  ]]
        """
        pass

    def _select_model(self, messages: List[Dict[str, str]]) -> Tuple[str, int]:
        """
        Selects the model to use for summarizing the text.

        :param messages: The messages for the language model.
        :type messages: list[dict[str, str]]
        :return: The model to use for summarizing the text and the maximum number of tokens to return.
        :rtype: tuple[str, int]
        """
        pass

    def _calculate_tokens(self, messages: List[Dict[str, str]]) -> int:
        pass

    @staticmethod
    def _summarize(
        model: str, messages: List[Dict[str, str]], max_return_tokens: int
    ) -> str:
        """
        Summarizes text.
        :param model: The model to use for summarizing the text.
        :type model: str
        :param messages: The messages for the language model.
        :type messages: list[dict[str, str]]
        :param max_return_tokens: The maximum number of tokens to return.
        :type max_return_tokens: int
        """
        pass
