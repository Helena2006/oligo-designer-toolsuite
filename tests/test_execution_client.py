############################################
# imports
############################################

import requests
import unittest
from unittest.mock import patch, Mock

from oligo_designer_toolsuite.model_execution_client import (
    ExecutionClient,
    ExecutionClientError,
)

############################################
# Tests
############################################

class TestExecutionClient(unittest.TestCase):
    def setUp(self):
        self.client = ExecutionClient(base_url="http://test:8000/")

    def test_run_model_success(self):
        fake_response = Mock()
        fake_response.json.return_value = {"scores": [0.9, 0.4]}
        fake_response.raise_for_status.return_value = None

        with patch("oligo_designer_toolsuite.model_execution_client._client.requests.post", return_value=fake_response) as mock_post:
            result = self.client.run_model(1, {"oligos": ["ACGT", "TTGA"]})

        self.assertEqual(result, {"scores": [0.9, 0.4]})
        mock_post.assert_called_once_with(
            "http://test:8000/run",
            json={"model_id": 1, "data": {"oligos": ["ACGT", "TTGA"]}},
            timeout=60,
        )

    def test_run_model_timeout(self):
        with patch("oligo_designer_toolsuite.model_execution_client._client.requests.post",
                   side_effect=requests.Timeout()):
            with self.assertRaises(ExecutionClientError):
                self.client.run_model(1, {})

    def test_run_model_connection_error(self):
        with patch("oligo_designer_toolsuite.model_execution_client._client.requests.post",
                   side_effect=requests.ConnectionError()):
            with self.assertRaises(ExecutionClientError):
                self.client.run_model(1, {})

    def test_run_model_http_error(self):
        fake_response = Mock()
        fake_response.status_code = 404
        fake_response.text = "Model not found"
        fake_response.raise_for_status.side_effect = requests.HTTPError()

        with patch("oligo_designer_toolsuite.model_execution_client._client.requests.post",
                   return_value=fake_response):
            with self.assertRaises(ExecutionClientError) as ctx:
                self.client.run_model(1, {})

        self.assertIn("404", str(ctx.exception))

    def test_run_model_invalid_json(self):
        fake_response = Mock()
        fake_response.raise_for_status.return_value = None
        fake_response.json.side_effect = ValueError()

        with patch("oligo_designer_toolsuite.model_execution_client._client.requests.post",
                   return_value=fake_response):
            with self.assertRaises(ExecutionClientError):
                self.client.run_model(1, {})