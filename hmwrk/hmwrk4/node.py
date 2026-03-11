from typing import Any, Optional

class Node:

    def __init__(self, item: Any, link: Optional['Node']=None) -> None:
        """
        Args:
            item (Any): The data stored by this node. Can be any type
            link (Node | None): The next node this node points to
        """
        self.item = item
        self.link = link

    def __repr__(self) -> str:
        """
        Returns:
            A string representation of the object
        """
        return f"Node({self.item})"
