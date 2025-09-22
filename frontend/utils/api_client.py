import requests

class APIClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url

    def generate_svg(self, provider, model, api_key, instructions):
        payload = {
            "provider": provider,
            "model": model,
            "api_key": api_key,
            "prompt": instructions,
            "use_memory": True
        }
        response = requests.post(f"{self.base_url}/api/v1/svg/generate", json=payload)
        response.raise_for_status()
        return response.json()

    def modify_svg(self, provider, model, api_key, svg_code, instructions):
        payload = {
            "provider": provider,
            "model": model,
            "api_key": api_key,
            "svg_code": svg_code,
            "instructions": instructions,
            "use_memory": True
        }
        response = requests.post(f"{self.base_url}/api/v1/svg/modify", json=payload)
        response.raise_for_status()
        return response.json()
