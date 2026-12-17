from urllib3.response import HTTPResponse

from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v1.api.authentication_api import AuthenticationApi


def test_claude_code_user_agent(monkeypatch):
    monkeypatch.setenv("CLAUDECODE", "1")
    configuration = Configuration(host="https://agent-identification.test", api_key={"apiKeyAuth": "test-key"})

    def request(method, url, *, headers, **kwargs):
        assert method == "GET"
        assert url == "https://agent-identification.test/api/v1/validate"
        assert headers["User-Agent"].endswith("; ai-agent claude-code)")
        return HTTPResponse(body=b'{"valid":true}', status=200, headers={"Content-Type": "application/json"})

    with ApiClient(configuration) as client:
        monkeypatch.setattr(client.rest_client.pool_manager, "request", request)
        assert AuthenticationApi(client).validate().valid is True
