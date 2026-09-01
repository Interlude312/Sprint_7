import allure

from constants import STATUS_CODE_OK


@allure.feature("Заказ")
@allure.story("Список заказов")
class TestOrdersList:

    @allure.title("Список заказов возвращается с кодом 200")
    def test_orders_list_returns_ok_status(self, order_client, created_order_track):
        response = order_client.get_list()
        assert response.status_code == STATUS_CODE_OK
        assert "orders" in response.json()

    @allure.title("Тело ответа содержит список заказов")
    def test_orders_list_contains_orders(self, order_client, created_order_track):
        response = order_client.get_list()
        body = response.json()
        assert "orders" in body
        assert isinstance(body["orders"], list)
        assert len(body["orders"]) > 0
