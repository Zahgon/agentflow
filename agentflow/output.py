"""
This module provides a class for managing output files. It creates a unique directory for each flow and allows saving files to that directory.
"""

import json
import os
from datetime import datetime
from typing import Union


class Output:
    """
    This class is responsible for managing output files. It creates a unique directory for each flow and provides a method to save files to that directory.
    """

    def __init__(self, flow_name: str):
        """
        Initializes the Output object with a unique directory for the flow.

        :param flow_name: The name of the flow.
        :type flow_name: str
        """
        pass

    def save(self, file_name: str, file_contents: Union[str, list, dict]) -> str:
        """
        Saves the file contents to a file in the flow's directory.

        :param file_name: The name of the file.
        :type file_name: str
        :param file_contents: The contents of the file.
        :type file_contents: Union[str, list, dict]
        :return: The path to the saved file.
        :rtype: str
        """
        pass
