"""
예제용 Lumache 라이브러리.
"""


class InvalidKindError(Exception):
    """잘못된 kind가 들어왔을 때 발생하는 예외."""
    pass


def get_random_ingredients(kind=None):
    """
    Return a list of random ingredients as strings.

    :param kind: Optional ``kind`` of ingredients.
    :type kind: list[str] or None
    :raises InvalidKindError: If the kind is invalid.
    :return: The ingredients list.
    :rtype: list[str]
    """

    return ["shells", "gorgonzola", "parsley"]
