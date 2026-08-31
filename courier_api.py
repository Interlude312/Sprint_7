import requests

from constants import COURIER_URL, COURIER_LOGIN_URL, REQUEST_TIMEOUT


class CourierClient:
    url = COURIER_URL
    login_url = COURIER_LOGIN_URL

    def create(self, payload):
        return requests.post(self.url, json=payload, timeout=REQUEST_TIMEOUT)

    def login(self, credentials):
        return requests.post(self.login_url, json=credentials, timeout=REQUEST_TIMEOUT)

    def delete(self, courier_id):
        return requests.delete(f"{self.url}/{courier_id}", timeout=REQUEST_TIMEOUT)
