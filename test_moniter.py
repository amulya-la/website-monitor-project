from unittest.mock import patch
import requests

def test_status_code():

    with patch("requests.get") as mock_get:
        mock_get.return_value.status_code = 200

        response = requests.get("https://www.google.com")

        assert response.status_code == 200