
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))

from notsofast import APIError, Client


class FakeResponse:
    def __init__(self, body):
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def read(self, size):
        return self.body


class ClientTests(unittest.TestCase):
    def test_invalid_success_responses_raise_api_error(self):
        responses = [
            b"not-json",
            b"[]",
            b'{"unexpected": "response"}',
        ]

        for body in responses:
            with self.subTest(body=body):
                client = Client()

                with patch.object(
                    client.opener, "open",
                    return_value=FakeResponse(body)
                ):
                    with self.assertRaises(APIError) as exc:
                        client.call("head", repository="demo")

                self.assertEqual(exc.exception.reason, "INVALID_RESPONSE")


if __name__ == "__main__":
    unittest.main()
