import sys
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import main
from fastapi.testclient import TestClient


class NovaEndpointTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(main.app)
        self.token_patch = patch.dict("os.environ", {"SENTINEL_GATEWAY_TOKEN": "test-token", "OPENAI_API_KEY": "test-provider-key"})
        self.token_patch.start()

    def tearDown(self):
        self.token_patch.stop()

    def test_requires_gateway_authentication(self):
        response = self.client.post("/v1/nova/assist", json={"message": "Aidez-moi"})
        self.assertEqual(response.status_code, 401)

    def test_rejects_empty_message(self):
        response = self.client.post(
            "/v1/nova/assist",
            headers={"Authorization": "Bearer test-token"},
            json={"message": ""},
        )
        self.assertEqual(response.status_code, 422)

    def test_returns_nova_reply_without_persisting_history(self):
        mock_provider = AsyncMock(return_value={
            "agent": "security", "provider": "openai", "model": "test-model", "content": "Voici les étapes prudentes."
        })
        with patch.object(main, "call_provider", new=mock_provider):
            response = self.client.post(
                "/v1/nova/assist",
                headers={"Authorization": "Bearer test-token"},
                json={"message": "J'ai reçu un SMS suspect", "context": "Hôte examiné : example.com · HTTP non chiffré", "provider": "openai"},
            )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["reply"], "Voici les étapes prudentes.")
        self.assertFalse(response.json()["history_persisted"])
        prompt = mock_provider.await_args.args[2]
        self.assertIn("Hôte examiné : example.com", prompt)
        self.assertIn("sans le présenter comme une preuve de malveillance", prompt)


if __name__ == "__main__":
    unittest.main()
