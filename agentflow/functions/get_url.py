import requests
from bs4 import BeautifulSoup

from agentflow.function import BaseFunction


class GetUrl(BaseFunction):
    """
    This class inherits from the BaseFunction class. It defines a function for fetching the contents of a URL.
    """

    def get_definition(self) -> dict:
        """
        Returns a dictionary that defines the function. It includes the function's name, description, and parameters.

        :return: A dictionary that defines the function.
        :rtype: dict
        """
        pass

    def execute(self, url: str, format: str = "html") -> str:
        """
        Fetches the contents of a URL. The URL and the format of the returned content are provided as parameters.

        :param url: The URL to fetch content from.
        :type url: str
        :param format: The format of the returned content. If 'html', the full HTML will be returned. If 'text', only the text will be returned.
        :type format: str
        :return: The contents of the URL.
        :rtype: str
        """
        pass
