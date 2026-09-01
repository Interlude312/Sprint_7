import allure

from constants import STATUS_CODE_OK, STATUS_CODE_BAD_REQUEST, STATUS_CODE_NOT_FOUND


@allure.feature("Заказ")
@allure.story("Принятие заказа")
class TestAcceptOrder:

    @allure.title("Успешное принятие заказа возвращает ok true")
    def test_accept_order_returns_ok_true(self, order_client, created_order, registered_courier_with_id):
        response = order_client.accept(created_order["id"], registered_courier_with_id["id"])
        assert response.status_code == STATUS_CODE_OK
        assert response.json() == {"ok": True}

    @allure.title("Принятие заказа без id курьера возвращает ошибку")
    def test_accept_order_without_courier_id_returns_error_status(self, order_client, created_order):
        response = order_client.accept(created_order["id"])
        assert response.status_code == STATUS_CODE_BAD_REQUEST
        assert "message" in response.json()

    @allure.title("Принятие заказа с несуществующим id курьера возвращает ошибку")
    def test_accept_order_with_nonexistent_courier_id_returns_error_status(self, order_client, created_order):
        response = order_client.accept(created_order["id"], 999999999)
        assert response.status_code == STATUS_CODE_NOT_FOUND
        assert "message" in response.json()

    @allure.title("Принятие заказа без id заказа возвращает ошибку")
    def test_accept_order_without_order_id_returns_error_status(self, order_client, registered_courier_with_id):
        response = order_client.accept("", registered_courier_with_id["id"])
        assert response.status_code == STATUS_CODE_NOT_FOUND
        assert "message" in response.json()

    @allure.title("Принятие заказа с несуществующим id заказа возвращает ошибку")
    def test_accept_order_with_nonexistent_order_id_returns_error_status(self, order_client, registered_courier_with_id):
        response = order_client.accept(999999999, registered_courier_with_id["id"])
        assert response.status_code == STATUS_CODE_NOT_FOUND
        assert "message" in response.json()
