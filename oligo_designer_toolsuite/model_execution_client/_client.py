############################################
# imports
############################################

import requests

class ExecutionClientError(Exception):
    """Error during communication with an ExecutionClient."""
    
class ExecutionClient:
    """Client for communicating with the execution layer."""
    def __init__(self, base_url: str="http://localhost:8000", timeout: float= 60) -> None:
        """Constructor for the ExecutionClient class"""
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        


    def run_model(self, model_id: int, data: dict) -> dict:
        url = f"{self.base_url}/run"
        payload = {"model_id": model_id, "data": data}

        try:
            response = requests.post(url, json=payload, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.Timeout as e:
            raise ExecutionClientError(
                f"Timeout after {self.timeout}s with model {model_id}"
            ) from e
        except requests.HTTPError as e:
            raise ExecutionClientError(
                f"Execution Layer throws error {response.status_code}: {response.text}"
            ) from e
        except requests.RequestException as e:
            raise ExecutionClientError(
                f"Execution Layer under {url} not available"
            ) from e
        except ValueError as e:
            raise ExecutionClientError("Response is no valid JSON") from e