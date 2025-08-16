import os
import requests

GRAPH_VERSION = "v18.0"  # You can bump if your app supports newer versions

class FacebookClient:
    def __init__(self, page_id: str, page_token: str):
        self.page_id = page_id
        self.page_token = page_token
        self.base = f"https://graph.facebook.com/{GRAPH_VERSION}"

    def _auth_params(self):
        return { "access_token": self.page_token }

    def post_text(self, message: str) -> dict:
        url = f"{self.base}/{self.page_id}/feed"
        data = {"message": message, **self._auth_params()}
        r = requests.post(url, data=data)
        try:
            return r.json()
        finally:
            print("FB post_text status:", r.status_code, r.text[:300])

    def post_photo(self, image_url: str, caption: str = "") -> dict:
        url = f"{self.base}/{self.page_id}/photos"
        data = {"url": image_url, "caption": caption, **self._auth_params()}
        r = requests.post(url, data=data)
        try:
            return r.json()
        finally:
            print("FB post_photo status:", r.status_code, r.text[:300])

    def list_recent_posts(self, limit: int = 5) -> dict:
        url = f"{self.base}/{self.page_id}/posts"
        params = {"limit": limit, **self._auth_params()}
        r = requests.get(url, params=params)
        return r.json()

    def get_comments_for_post(self, post_id: str, limit: int = 25) -> dict:
        url = f"{self.base}/{post_id}/comments"
        params = {"limit": limit, **self._auth_params()}
        r = requests.get(url, params=params)
        return r.json()

    def reply_to_comment(self, comment_id: str, message: str) -> dict:
        url = f"{self.base}/{comment_id}/comments"
        data = {"message": message, **self._auth_params()}
        r = requests.post(url, data=data)
        try:
            return r.json()
        finally:
            print("FB reply_to_comment status:", r.status_code, r.text[:300])

    # Messenger replies require pages_messaging permission + webhook setup.
    # Provided for completeness; will only work if your app is approved & configured.
    def send_message(self, recipient_psid: str, text: str) -> dict:
        url = f"https://graph.facebook.com/{GRAPH_VERSION}/me/messages"
        data = {
            "recipient": {"id": recipient_psid},
            "message": {"text": text},
            **self._auth_params()
        }
        r = requests.post(url, json=data)
        try:
            return r.json()
        finally:
            print("FB send_message status:", r.status_code, r.text[:300])
