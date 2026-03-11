###############################################################################
# Collaboration                                                               #
# -------------                                                               #
# You can collaborate with up to 3 classmates (for a total of 4 students per  #
# group). If you do so, remember not to share code directly. Discussions are  #
# fine, code sharing is not. Also note that all have to submit individually.  #
#                                                                             #
# Enter any collaborators here:                                               #
# Collaborator 1:                                                             #
# Collaborator 2:                                                             #
# Collaborator 3:                                                             #
###############################################################################
from typing import List

class Profile:
    """Class representing a user's profile."""

    def __init__(self, username: str, password: str, screen_name: str, email: str) -> None:
        """
        Args:
            username (str): The username for this profile
            password (str): The password used to access this account
            screen_name (str): The name that is displayed with this profile
            email (str): The email associated with this Profile
        """
        self.username = username
        self.password = password
        self.screen_name = screen_name
        self.email = email

    def modify_profile(self, password=None, screen_name=None, email=None) -> None:
        """
        Modifies the user profile based on the new input
        All arguments are optional

        Args:
            password (str): The new password for this profile
            screen_name (str): The new screen_name for this profile
            email (str): The new email for this profile
        """
        if password:
            self.password = password

        if screen_name:
            self.screen_name = screen_name
        
        if email:
            self.email = email

    def __str__(self) -> str:
        """ Return a string representation of the Profile."""
        return f"Profile - Username: {self.username}, Screen Name: {self.screen_name}, Email: {self.email}"

class Activity:
    """Base class representing an activity."""

    def __init__(self, user, content: str) -> None:
        """
        Args:
            user (User): The user executing this activity
            content (str): The contents of this activity
        """
        self.user = user
        self.content = content

    def __str__(self) -> str:
        """ Return a string representation of the Activity."""
        return f"Activity - User: {self.user.profile.username}, Content: {self.content}"


class Post(Activity):
    """Class representing a user's post."""
    def __init__(self, user, content) -> None:
        """
        Args:
            user (User): The user executing this activity
            content (str): The contents of this activity
        """
        super().__init__(user, content)

    def __str__(self) -> str:
        """ Return a string representation of the Post. """
        return f"Post - {super().__str__()}"
    

class Message(Activity):
    """Class representing a user's message to another user."""

    def __init__(self, user, receiver, content: str) -> None:
        """
        Args:
            user (User): The user executing this activity
            receiver (User): The user receiving the message from user
            content (str): The contents of this activity
        """
        super().__init__(user, content)
        self.receiver = receiver

    def __str__(self) -> str:
        """ Return a string representation of the Message."""
        return f"Message - {super().__str__()}, Receiver: {self.receiver.profile.username}"


class User:
    """Class representing a user in the social network."""

    def __init__(self, username: str, password: str, screen_name: str, email: str) -> None:
        """
        Args:
            username (str): The username for this profile
            password (str): The password used to access this account
            screen_name (str): The name that is displayed with this profile
            email (str): The email associated with this Profile
        """
        self.profile = Profile(username, password, screen_name, email)
        self.posts: List[Post] = list()
        self.messages: List[Message] = list()

    def create_post(self, content: str) -> Post:
        """Create a new post for the user.
        Args:
            content (str): The content of the post.

        Returns:
            Post: The created post.

        Raises:
            ValueError: If the content of the post is empty.
        """
        if content == "":
            raise ValueError

        post = Post(self, content)
        self.posts.append(post)
        
        return post


    def send_message(self, receiver, content: str) -> Message:
        """Send a message from the user to the specified receiver.

        Args:
            receiver (User): The user receiving the message.
            content (str): The content of the message.

        Returns:
            Message: The created message.

        Raises:
            ValueError: If the receiver ID or message content is empty.
        """
        # Checks neither value is empty
        if not content or not receiver.profile.username:
            raise ValueError

        message = Message(self, receiver, content)
        self.messages.append(message)

        return message

    def __str__(self) -> str:
        """ Return a string representation of the User."""
        return f"User - {self.profile}"

# Example usage:
if __name__ == "__main__":
    user1 = User("user1", "password1", "User One", "user1@example.com")
    user2 = User("user2", "password2", "User Two", "user2@example.com")

    post1 = user1.create_post("This is my first post!")
    message1 = user2.send_message(user1, "Hi User One! How are you?")
    print(post1)
    print(message1)
    user1.profile.modify_profile(email="User1_1@uconn.edu")
    print(user1)
    print(user2)

