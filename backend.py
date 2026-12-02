import json
from urllib.request import Request, urlopen


class OllamaBackend:
    def __init__(self):
        self.base_url = "http://127.0.0.1:11434"

    def request(self, endpoint, payload=None):
        data = None

        if payload is not None:
            data = json.dumps(payload).encode("utf-8")

        request = Request(
            self.base_url + endpoint,
            data=data,
            headers={"Content-Type": "application/json"}
        )

        with urlopen(request, timeout=180) as response:
            return json.loads(response.read())

    def models(self):
        return self.request("/api/tags")

    def generate(self, model, prompt, temperature=0.2):
        return self.request("/api/generate", {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": temperature}
        })

    def chat(self, model, messages):
        return self.request("/api/chat", {
            "model": model,
            "messages": messages,
            "stream": False
        })
