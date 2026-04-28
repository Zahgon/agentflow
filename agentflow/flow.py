"""
This module defines the Flow and Task classes which are used to load and execute a series of tasks defined in a JSON file.
Each task is processed by the LLM (Large Language Model) and the results are saved in a JSON file.
"""

import json
import logging
import os
import re

from agentflow.function import Function
from agentflow.llm import LLM, Settings
from agentflow.output import Output


class Task:
    """
    Represents a task to be processed by the LLM.

    :param action: The action to be performed by the task.
    :type action: str
    :param settings: Settings for the task. Defaults to an empty Settings object.
    :type settings: Settings, optional
    """

    def __init__(self, action: str, settings: Settings = None):
        self.action = action
        self.settings = settings if settings else Settings()


class Flow:
    """
    Represents a flow of tasks loaded from a JSON file.

    :param name: The name of the flow.
    :type name: str
    :param variables: Variables to be used in the flow. Defaults to an empty dictionary.
    :type variables: dict, optional
    :param flows_path: The base path to the flows directory. If not set, will be agentflow/flows.
    :type flows_path: str, optional
    """

    def __init__(self, name: str, variables: dict = None, flows_path: str = None):
        pass

    def _load_flow(self, name: str) -> None:
        """
        Load flow from a JSON file.

        :param name: The name of the flow.
        :type name: str
        :raises FileNotFoundError: If the JSON file does not exist.
        """
        pass

    def _validate_and_format_messages(self, variables: dict) -> None:
        """
        Validate and format messages with provided variables.

        :param variables: Variables to be used in the flow.
        :type variables: dict
        :raises ValueError: If there are extra or missing variables.
        """
        pass

    def _format_messages(self, variables: dict) -> None:
        """
        Format messages with provided variables.

        :param variables: Variables to be used in the flow.
        :type variables: dict
        """
        pass

    @staticmethod
    def _format_message(message: str, variables: dict) -> str:
        """
        Format a single message with provided variables.

        :param message: The message to be formatted.
        :type message: str
        :param variables: Variables to be used in the flow.
        :type variables: dict
        :return: The formatted message.
        :rtype: str
        """
        pass

    def run(self):
        """
        Run the flow.

        The flow is processed by the LLM and the results are saved in a JSON file.
        """
        pass

    def _get_initial_messages(self) -> list:
        """
        Get initial system and user messages.

        :return: A list of initial messages.
        :rtype: list
        """
        pass

    def _get_functions(self) -> list:
        """
        Get function definitions for tasks with function calls.
        """
        pass

    def _process_task(self, task: Task):
        """
        Process a single task.

        :param task: The task to be processed.
        :type task: Task
        """
        pass

    def _process_message(self, message) -> None:
        """
        Process a message from the assistant.

        :param message: The message from the assistant.
        :type message: Message
        """
        pass

    def _process_function_call(self, message, task: Task) -> None:
        """
        Process a function call from the assistant.

        :param message: The message from the assistant.
        :type message: Message
        :param task: The task to be processed.
        :type task: Task
        """
        pass
