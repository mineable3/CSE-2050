import unittest
from hw2 import Profile, Activity, Post, Message, User

class TestProfile(unittest.TestCase):
    """Test cases for the Profile class."""
    def setUp(self):
        self.profile = Profile("Emmet Spaeth", "password12345!", "Emmet", "emmet@example.com")

    def test_check_all_values(self):
        self.assertEqual(self.profile.username, "Emmet Spaeth")
        self.assertEqual(self.profile.password, "password12345!")
        self.assertEqual(self.profile.screen_name, "Emmet")
        self.assertEqual(self.profile.email, "emmet@example.com")

    def test_modify_profile(self):
        self.profile.modify_profile(password="amUchM0reSecuRePassword", screen_name="Bob", email="hi@example.com")

        self.assertEqual(self.profile.password, "amUchM0reSecuRePassword")
        self.assertEqual(self.profile.screen_name, "Bob")
        self.assertEqual(self.profile.email, "hi@example.com")

class TestActivity(unittest.TestCase): 
    """Test cases for the Activity class."""
    def setUp(self):
        self.user = User("Emmet Spaeth", "password12345!", "Emmet", "emmet@example.com")
        self.activity = Activity(self.user, "testing testing")

    def test_checking_string(self):
        self.assertEqual(self.activity.__str__(), "Activity - User: Emmet Spaeth, Content: testing testing")

class TestPost(unittest.TestCase):
    """Test cases for the Post class."""
    def setUp(self):
        self.user = User("Emmet Spaeth", "password12345!", "Emmet", "emmet@example.com")
        self.post = Post(self.user, "post testing")

    def test_checking_string(self):
        self.assertEqual(self.post.__str__(), "Post - Activity - User: Emmet Spaeth, Content: post testing")

class TestMessage(unittest.TestCase):
    """Test cases for the Message class."""

    def setUp(self):
        self.user = User("Emmet Spaeth", "password12345!", "Emmet", "emmet@example.com")
        self.receiver = User("user2", "password2", "User Two", "user2@example.com")
        self.message = Message(self.user, self.receiver, "post testing")

    def test_checking_string(self):
        self.assertEqual(self.message.__str__(), f"Message - Activity - User: {self.user.profile.username}, Content: {self.message.content}, Receiver: {self.receiver.profile.username}")

class TestUser(unittest.TestCase):
    """Test cases for the User class."""
    
    def setUp(self):
        self.user = User("user1", "password1", "User One", "user1@example.com")
        self.receiver = User("user2", "password2", "User Two", "user2@example.com")

    def test_create_post(self):
        """Test creating a post for a user."""
        post = self.user.create_post("Test Post Content")
        # Check if the post is added to the user's posts list
        self.assertIn(post, self.user.posts)
        # Check if the user is correct
        self.assertEqual(post.user, self.user)
        # Check if the content of the post is correct
        self.assertEqual(post.content, "Test Post Content")
    
    def test_send_message(self):
        """Test sending a message to another user."""
        message = self.user.send_message(self.receiver, "Test Message Content")
        # Check if the post is added to the user's posts list
        self.assertIn(message, self.user.messages)
        # Check if the user is correct
        self.assertEqual(message.user, self.user)
        # Check if the receiver is correct
        self.assertEqual(message.receiver, self.receiver)
        # Check if the content of the post is correct
        self.assertEqual(message.content, "Test Message Content")

    def check_string(self):
        self.assertEqual(self.user.__str__(), f"User - {self.profile}")

if __name__ == "__main__":
    unittest.main()

