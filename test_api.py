import unittest
from unittest.mock import patch
from fastapi.testclient import TestClient
from api import app


class TestInferenceAPI(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_root(self):
        self.assertEqual(self.client.get("/").status_code, 200)

    @patch("api.backend.models")
    def test_health(self, mock):
        mock.return_value = {"models": []}
        self.assertEqual(
            self.client.get("/health").json()["status"],
            "healthy"
        )

    @patch("api.backend.models")
    def test_unavailable(self, mock):
        mock.side_effect = ConnectionError()
        self.assertEqual(
            self.client.get("/health").status_code, 503
        )

    @patch("api.backend.generate")
    def test_generate(self, mock):
        mock.return_value = {"response": "Hello"}
        response = self.client.post(
            "/v1/generate", json={"prompt": "Hello"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["response"], "Hello")

    @patch("api.backend.chat")
    def test_chat(self, mock):
        mock.return_value = {
            "message": {"role": "assistant", "content": "Hello"}
        }
        response = self.client.post("/v1/chat", json={
            "messages": [{"role": "user", "content": "Hello"}]
        })
        self.assertEqual(response.status_code, 200)

    def test_invalid_prompt(self):
        response = self.client.post(
            "/v1/generate", json={"prompt": ""}
        )
        self.assertEqual(response.status_code, 422)


if __name__ == "__main__":
    unittest.main()
