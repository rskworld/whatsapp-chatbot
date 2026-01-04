import unittest
import sys
import os

# Add parent directory to path to import bot_logic
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from bot_logic import process_message

class TestBotLogic(unittest.TestCase):
    
    def setUp(self):
        pass

    def test_greeting(self):
        response = process_message("Hello", "12345")
        self.assertIn("Welcome", response)

    def test_services_command(self):
        response = process_message("1", "12345")
        self.assertIn("Our Services", response)

    def test_sentiment_neg(self):
        response = process_message("I hate this huge error help me", "12345")
        self.assertIn("tough time", response)

if __name__ == '__main__':
    unittest.main()
