"""Unit Tests for Client"""

from unittest.mock import MagicMock, patch

import pytest
import requests
from requests.exceptions import SSLError, Timeout, TooManyRedirects

from PyPowerStore.client import Client
from PyPowerStore.utils.exception import PowerStoreException



class TestClient:
    """
    Unit tests for Client class
    """

    @pytest.fixture
    def client(self):
        """
        Initializes an instance of Client for testing
        """
        return Client(
            username="test_user",
            password="test_password",
            verify=False,
            application_type="test_app",
            timeout=10,
        )

    @pytest.fixture
    def client_with_logging(self):
        """
        Initializes an instance of Client with logging enabled
        """
        return Client(
            username="test_user",
            password="test_password",
            verify=False,
            application_type="test_app",
            timeout=10,
            enable_log=True,
        )

    def test_client_initialization_default_timeout(self):
        """
        Test client initialization with default timeout
        """
        client = Client(
            username="test_user",
            password="test_password",
            verify=False,
            application_type="test_app",
        )
        assert client.timeout is not None

    def test_client_initialization_with_logging(self, client_with_logging):
        """
        Test client initialization with logging enabled
        """
        assert client_with_logging.username == "test_user"
        assert client_with_logging.password == "test_password"

    def test_fetch_response_with_payload(self, client):
        """
        Test fetch_response with payload
        """
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"id": "test_id"}

        with patch.object(requests, "request", return_value=mock_response):
            with patch.object(client.auth_manager, "get_token_and_cookie", return_value={"DELL-EMC-TOKEN": "token", "Cookie": "cookie"}):
                response = client.fetch_response(
                    "POST",
                    "https://10.0.0.1/api/rest/volume",
                    payload={"name": "test_volume"},
                )
                assert response.status_code == 200

    def test_fetch_response_with_querystring(self, client):
        """
        Test fetch_response with querystring
        """
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [{"id": "test_id"}]

        with patch.object(requests, "request", return_value=mock_response):
            with patch.object(client.auth_manager, "get_token_and_cookie", return_value={"DELL-EMC-TOKEN": "token", "Cookie": "cookie"}):
                response = client.fetch_response(
                    "GET",
                    "https://10.0.0.1/api/rest/volume",
                    querystring={"select": "id,name"},
                )
                assert response.status_code == 200

    def test_fetch_response_with_range(self, client):
        """
        Test fetch_response with range header
        """
        mock_response = MagicMock()
        mock_response.status_code = 206
        mock_response.json.return_value = [{"id": "test_id"}]

        with patch.object(requests, "request", return_value=mock_response):
            with patch.object(client.auth_manager, "get_token_and_cookie", return_value={"DELL-EMC-TOKEN": "token", "Cookie": "cookie"}):
                response = client.fetch_response(
                    "GET",
                    "https://10.0.0.1/api/rest/volume",
                    myrange="0-99",
                )
                assert response.status_code == 206

    def test_fetch_response_with_engvis_header(self, client):
        """
        Test fetch_response with DELL-VISIBILITY header for internal entities
        """
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [{"id": "test_id"}]

        with patch.object(requests, "request", return_value=mock_response) as mock_request:
            with patch.object(client.auth_manager, "get_token_and_cookie", return_value={"DELL-EMC-TOKEN": "token", "Cookie": "cookie"}):
                client.fetch_response(
                    "GET",
                    "https://10.0.0.1/api/rest/remote_support",
                )
                call_args = mock_request.call_args
                assert call_args[1]["headers"]["DELL-VISIBILITY"] == "internal"

    def test_fetch_response_no_payload_no_querystring(self, client):
        """
        Test fetch_response without payload or querystring
        """
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [{"id": "test_id"}]

        with patch.object(requests, "request", return_value=mock_response):
            with patch.object(client.auth_manager, "get_token_and_cookie", return_value={"DELL-EMC-TOKEN": "token", "Cookie": "cookie"}):
                response = client.fetch_response(
                    "GET",
                    "https://10.0.0.1/api/rest/volume",
                )
                assert response.status_code == 200

    def test_is_valid_response_true(self, client):
        """
        Test is_valid_response returns True for valid status codes
        """
        mock_response = MagicMock()
        mock_response.status_code = 200
        assert client.is_valid_response(mock_response) is True

        mock_response.status_code = 201
        assert client.is_valid_response(mock_response) is True

        mock_response.status_code = 204
        assert client.is_valid_response(mock_response) is True

    def test_is_valid_response_false(self, client):
        """
        Test is_valid_response returns False for invalid status codes
        """
        mock_response = MagicMock()
        mock_response.status_code = 400
        assert client.is_valid_response(mock_response) is False

        mock_response.status_code = 500
        assert client.is_valid_response(mock_response) is False

    def test_raise_http_exception_500(self, client):
        """
        Test raise_http_exception for 500 status code
        """
        mock_response = MagicMock()
        mock_response.status_code = 500
        mock_response.reason = "Internal Server Error"
        mock_response.json.return_value = {"messages": [{"message_l10n": "Error"}]}

        with pytest.raises(PowerStoreException) as exc_info:
            client.raise_http_exception(mock_response)
        assert "500" in str(exc_info.value)

    def test_raise_http_exception_401(self, client):
        """
        Test raise_http_exception for 401 status code
        """
        mock_response = MagicMock()
        mock_response.status_code = 401
        mock_response.reason = "Unauthorized"
        mock_response.json.return_value = {}

        with pytest.raises(PowerStoreException) as exc_info:
            client.raise_http_exception(mock_response)
        assert "401" in str(exc_info.value)
        assert "Authentication required" in str(exc_info.value)

    def test_raise_http_exception_403(self, client):
        """
        Test raise_http_exception for 403 status code
        """
        mock_response = MagicMock()
        mock_response.status_code = 403
        mock_response.reason = "Forbidden"
        mock_response.json.return_value = {"messages": [{"message_l10n": "Not allowed"}]}

        with pytest.raises(PowerStoreException) as exc_info:
            client.raise_http_exception(mock_response)
        assert "403" in str(exc_info.value)
        assert "authorization failure" in str(exc_info.value)

    def test_raise_http_exception_404(self, client):
        """
        Test raise_http_exception for 404 status code
        """
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_response.reason = "Not Found"
        mock_response.json.return_value = {"messages": [{"message_l10n": "Not found"}]}

        with pytest.raises(PowerStoreException) as exc_info:
            client.raise_http_exception(mock_response)
        assert "404" in str(exc_info.value)
        assert "not found" in str(exc_info.value)

    def test_raise_http_exception_405(self, client):
        """
        Test raise_http_exception for 405 status code
        """
        mock_response = MagicMock()
        mock_response.status_code = 405
        mock_response.reason = "Method Not Allowed"
        mock_response.json.return_value = {}

        with pytest.raises(PowerStoreException) as exc_info:
            client.raise_http_exception(mock_response)
        assert "405" in str(exc_info.value)

    def test_raise_http_exception_406(self, client):
        """
        Test raise_http_exception for 406 status code
        """
        mock_response = MagicMock()
        mock_response.status_code = 406
        mock_response.reason = "Not Acceptable"
        mock_response.json.return_value = {}

        with pytest.raises(PowerStoreException) as exc_info:
            client.raise_http_exception(mock_response)
        assert "406" in str(exc_info.value)

    def test_raise_http_exception_415(self, client):
        """
        Test raise_http_exception for 415 status code
        """
        mock_response = MagicMock()
        mock_response.status_code = 415
        mock_response.reason = "Unsupported Media Type"
        mock_response.json.return_value = {}

        with pytest.raises(PowerStoreException) as exc_info:
            client.raise_http_exception(mock_response)
        assert "415" in str(exc_info.value)

    def test_raise_http_exception_416(self, client):
        """
        Test raise_http_exception for 416 status code
        """
        mock_response = MagicMock()
        mock_response.status_code = 416
        mock_response.reason = "Range Not Satisfiable"
        mock_response.json.return_value = {}

        with pytest.raises(PowerStoreException) as exc_info:
            client.raise_http_exception(mock_response)
        assert "416" in str(exc_info.value)

    def test_raise_http_exception_422(self, client):
        """
        Test raise_http_exception for 422 status code
        """
        mock_response = MagicMock()
        mock_response.status_code = 422
        mock_response.reason = "Unprocessable Entity"
        mock_response.json.return_value = {}

        with pytest.raises(PowerStoreException) as exc_info:
            client.raise_http_exception(mock_response)
        assert "422" in str(exc_info.value)

    def test_raise_http_exception_503(self, client):
        """
        Test raise_http_exception for 503 status code
        """
        mock_response = MagicMock()
        mock_response.status_code = 503
        mock_response.reason = "Service Unavailable"
        mock_response.json.return_value = {}

        with pytest.raises(PowerStoreException) as exc_info:
            client.raise_http_exception(mock_response)
        assert "503" in str(exc_info.value)

    def test_raise_http_exception_other(self, client):
        """
        Test raise_http_exception for other status codes
        """
        mock_response = MagicMock()
        mock_response.status_code = 418
        mock_response.reason = "I'm a teapot"
        mock_response.json.return_value = {"error": "teapot"}

        with pytest.raises(PowerStoreException) as exc_info:
            client.raise_http_exception(mock_response)
        assert "418" in str(exc_info.value)

    def test_get_total_size_from_content_range(self, client):
        """
        Test get_total_size_from_content_range
        """
        content_range = "0-99/789"
        total_size = client.get_total_size_from_content_range(content_range)
        assert total_size == 789

    def test_request_with_all_pages(self, client):
        """
        Test request with all_pages parameter for pagination
        """
        mock_response_1 = MagicMock()
        mock_response_1.status_code = 206
        mock_response_1.headers = {"content-range": "0-99/2500"}
        mock_response_1.json.return_value = [{"id": f"id_{i}"} for i in range(100)]

        mock_response_2 = MagicMock()
        mock_response_2.status_code = 200
        mock_response_2.json.return_value = [{"id": f"id_{i}"} for i in range(100, 2100)]

        mock_response_3 = MagicMock()
        mock_response_3.status_code = 200
        mock_response_3.json.return_value = [{"id": f"id_{i}"} for i in range(2100, 2500)]

        with patch.object(client, "fetch_response", side_effect=[mock_response_1, mock_response_2, mock_response_3]):
            result = client.request(
                "GET",
                "https://10.0.0.1/api/rest/volume",
                all_pages=True,
            )
            assert len(result) == 2500

    def test_request_with_204_response(self, client):
        """
        Test request with 204 No Content response
        """
        mock_response = MagicMock()
        mock_response.status_code = 204

        with patch.object(client, "fetch_response", return_value=mock_response):
            result = client.request(
                "DELETE",
                "https://10.0.0.1/api/rest/volume/test_id",
            )
            assert result is None

    def test_request_with_201_empty_content(self, client):
        """
        Test request with 201 Created and empty content
        """
        mock_response = MagicMock()
        mock_response.status_code = 201
        mock_response.content = b""

        with patch.object(client, "fetch_response", return_value=mock_response):
            result = client.request(
                "POST",
                "https://10.0.0.1/api/rest/volume",
                payload={"name": "test"},
            )
            assert result is None

    def test_request_with_value_error(self, client):
        """
        Test request with ValueError during JSON parsing
        """
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.side_effect = ValueError("Invalid JSON")

        with patch.object(client, "fetch_response", return_value=mock_response):
            with pytest.raises(PowerStoreException) as exc_info:
                client.request(
                    "GET",
                    "https://10.0.0.1/api/rest/volume",
                )
            assert exc_info.value.err_code == PowerStoreException.VALUE_ERROR

    def test_request_with_ssl_error(self, client):
        """
        Test request with SSLError
        """
        with patch.object(client, "fetch_response", side_effect=SSLError("SSL Error")):
            with pytest.raises(PowerStoreException) as exc_info:
                client.request(
                    "GET",
                    "https://10.0.0.1/api/rest/volume",
                )
            assert exc_info.value.err_code == PowerStoreException.SSL_ERROR

    def test_request_with_connection_error(self, client):
        """
        Test request with ConnectionError
        """
        with patch.object(client, "fetch_response", side_effect=ConnectionError("Connection failed")):
            with pytest.raises(PowerStoreException) as exc_info:
                client.request(
                    "GET",
                    "https://10.0.0.1/api/rest/volume",
                )
            assert exc_info.value.err_code == PowerStoreException.CONNECTION_ERROR

    def test_request_with_too_many_redirects(self, client):
        """
        Test request with TooManyRedirects
        """
        with patch.object(client, "fetch_response", side_effect=TooManyRedirects("Too many redirects")):
            with pytest.raises(PowerStoreException) as exc_info:
                client.request(
                    "GET",
                    "https://10.0.0.1/api/rest/volume",
                )
            assert exc_info.value.err_code == PowerStoreException.TOO_MANY_REDIRECTS_ERROR

    def test_request_with_timeout(self, client):
        """
        Test request with Timeout
        """
        with patch.object(client, "fetch_response", side_effect=Timeout("Request timeout")):
            with pytest.raises(PowerStoreException) as exc_info:
                client.request(
                    "GET",
                    "https://10.0.0.1/api/rest/volume",
                )
            assert exc_info.value.err_code == PowerStoreException.TIMEOUT_ERROR

    def test_request_with_os_error(self, client):
        """
        Test request with OSError
        """
        with patch.object(client, "fetch_response", side_effect=OSError("OS Error")):
            with pytest.raises(PowerStoreException) as exc_info:
                client.request(
                    "GET",
                    "https://10.0.0.1/api/rest/volume",
                )
            assert exc_info.value.err_code == PowerStoreException.SOCKET_ERR

    def test_request_with_invalid_response_in_pagination(self, client):
        """
        Test request with invalid response during pagination
        """
        mock_response_1 = MagicMock()
        mock_response_1.status_code = 206
        mock_response_1.headers = {"content-range": "0-99/200"}
        mock_response_1.json.return_value = [{"id": f"id_{i}"} for i in range(100)]

        mock_response_2 = MagicMock()
        mock_response_2.status_code = 500
        mock_response_2.reason = "Internal Server Error"
        mock_response_2.json.return_value = {"error": "Server error"}

        with patch.object(client, "fetch_response", side_effect=[mock_response_1, mock_response_2]):
            with pytest.raises(PowerStoreException):
                client.request(
                    "GET",
                    "https://10.0.0.1/api/rest/volume",
                    all_pages=True,
                )
