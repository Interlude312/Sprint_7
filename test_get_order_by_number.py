import allure

from constants import STATUS_CODE_OK, STATUS_CODE_BAD_REQUEST, STATUS_CODE_NOT_FOUND


@allure.feature("Заказ")
@allure.story("Получение заказа по номеру")
class TestGetOrderByNumber:

    @allure.title("Успешный запрос возвращает объект с заказом")
    def test_get_order_by_track_returns_order(self, order_client, created_order_track):
        response = order_client.get_by_track(created_order_track)
        assert response.status_code == STATUS_CODE_OK
        assert "order" in response.json()

    @allure.title("Запрос без номера заказа возвращает ошибку")
    def test_get_order_without_track_returns_error_status(self, order_client):
        response = order_client.get_by_track()
        assert response.status_code == STATUS_CODE_BAD_REQUEST
        assert "message" in response.json()

    @allure.title("Запрос с несуществующим номером заказа возвращает ошибку")
    def test_get_order_with_nonexistent_track_returns_error_status(self, order_client):
        response = order_client.get_by_track(999999999)
        assert response.status_code == STATUS_CODE_NOT_FOUND
        assert "message" in response.json()
