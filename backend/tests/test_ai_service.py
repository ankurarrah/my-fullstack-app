import unittest
from app.services.ai_service import AiService

class TestAiService(unittest.TestCase):

    def setUp(self):
        self.ai_service = AiService()

    def test_process_request(self):
        input_data = {"prompt": "Hello, AI!"}
        response = self.ai_service.process_request(input_data)
        self.assertIn("response", response)
        self.assertIsInstance(response["response"], str)

    def test_handle_invalid_input(self):
        input_data = {"invalid_key": "Hello, AI!"}
        with self.assertRaises(ValueError):
            self.ai_service.process_request(input_data)

if __name__ == '__main__':
    unittest.main()