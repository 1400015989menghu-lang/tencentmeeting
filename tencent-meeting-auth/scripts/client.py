#!/usr/bin/env python3
"""
Tencent Meeting REST API Client with TC3-HMAC-SHA256 Authentication.

Environment variables required:
  TENCENT_MEETING_APP_ID   - Enterprise AppId
  TENCENT_MEETING_SDK_ID   - Application SdkId
  TENCENT_MEETING_SECRET_ID  - SecretId (X-TC-Key)
  TENCENT_MEETING_SECRET_KEY - SecretKey for HMAC signing

Usage:
    from client import TencentMeetingClient

    client = TencentMeetingClient()
    resp = client.request("POST", "/v1/meetings", json_body={"userid": "test", ...})
    print(resp)
"""

import hashlib
import hmac
import base64
import json
import os
import random
import time
import urllib.parse
import requests


BASE_URL = "https://api.meeting.qq.com"


class TencentMeetingClient:
    """HTTP client for Tencent Meeting REST API with automatic HMAC signing."""

    def __init__(self, app_id=None, sdk_id=None, secret_id=None, secret_key=None):
        self.app_id = app_id or os.environ.get("TENCENT_MEETING_APP_ID", "")
        self.sdk_id = sdk_id or os.environ.get("TENCENT_MEETING_SDK_ID", "")
        self.secret_id = secret_id or os.environ.get("TENCENT_MEETING_SECRET_ID", "")
        self.secret_key = secret_key or os.environ.get("TENCENT_MEETING_SECRET_KEY", "")
        if not all([self.app_id, self.secret_id, self.secret_key]):
            raise ValueError(
                "Missing credentials. Set TENCENT_MEETING_APP_ID, "
                "TENCENT_MEETING_SECRET_ID, TENCENT_MEETING_SECRET_KEY env vars."
            )

    def _sign(self, method, uri, body, timestamp, nonce):
        """Compute TC3-HMAC-SHA256 signature."""
        header_string = (
            f"X-TC-Key={self.secret_id}"
            f"&X-TC-Nonce={nonce}"
            f"&X-TC-Timestamp={timestamp}"
        )
        to_sign = f"{method}\n{header_string}\n{uri}\n{body}"
        hash_bytes = hmac.new(
            self.secret_key.encode("utf-8"),
            to_sign.encode("utf-8"),
            hashlib.sha256,
        ).digest()
        return base64.b64encode(hash_bytes).decode("utf-8")

    def request(self, method, uri, json_body=None, params=None):
        """
        Send an authenticated request to the Tencent Meeting API.

        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            uri: API path, e.g. "/v1/meetings"
            json_body: dict for request body (POST/PUT)
            params: dict for query parameters (GET)

        Returns:
            dict: Parsed JSON response

        Raises:
            requests.HTTPError: On non-2xx responses
        """
        method = method.upper()
        timestamp = str(int(time.time()))
        nonce = str(random.randint(10000, 99999))

        if params:
            query = urllib.parse.urlencode(params, doseq=True)
            full_uri = f"{uri}?{query}"
        else:
            full_uri = uri

        body = json.dumps(json_body) if json_body else ""

        signature = self._sign(method, full_uri, body, timestamp, nonce)

        headers = {
            "Content-Type": "application/json",
            "X-TC-Key": self.secret_id,
            "X-TC-Timestamp": timestamp,
            "X-TC-Nonce": nonce,
            "X-TC-Signature": signature,
            "AppId": self.app_id,
            "X-TC-Registered": "1",
        }
        if self.sdk_id:
            headers["SdkId"] = self.sdk_id

        url = f"{BASE_URL}{full_uri}"
        resp = requests.request(method, url, headers=headers, data=body, timeout=30)
        resp.raise_for_status()
        return resp.json() if resp.text else {}


if __name__ == "__main__":
    client = TencentMeetingClient()
    print("Client initialized successfully. Credentials loaded.")
