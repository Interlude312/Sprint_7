import allure
import requests

from constants import (
    ORDERS_URL,
    ORDERS_TRACK_URL,
    ORDERS_ACCEPT_URL,
    ORDERS_CANCEL_URL,
    REQUEST_TIMEOUT,
)


class OrderClient:
    url = ORDERS_URL
    track_url = ORDERS_TRACK_URL
    accept_url = ORDERS_ACCEPT_URL
    cancel_url = ORDERS_CANCEL_URL

    @allure.step("Создание заказа")
    def create(self, payload):
        return requests.post(self.url, json=payload, timeout=REQUEST_TIMEOUT)

    @allure.step("Получение списка заказов")
    def get_list(self):
        return requests.get(self.url, timeout=REQUEST_TIMEOUT)

    @allure.step("Получение заказа по номеру")
    def get_by_track(self, track=None):
        params = {"t": track} if track is not None else {}
        return requests.get(self.track_url, params=params, timeout=REQUEST_TIMEOUT)

    @allure.step("Принятие заказа курьером")
    def accept(self, order_id, courier_id=None):
        params = {"courierId": courier_id} if courier_id is not None else {}
        return requests.put(f"{self.accept_url}/{order_id}", params=params, timeout=REQUEST_TIMEOUT)

    @allure.step("Отмена заказа")
    def cancel(self, track):
        return requests.put(self.cancel_url, params={"track": track}, timeout=REQUEST_TIMEOUT)
