import allure

from constants import STATUS_CODE_OK, STATUS_CODE_NOT_FOUND


@allure.feature("Курьер")
@allure.story("Удаление курьера")
class TestDeleteCourier:

    @allure.title("Успешное удаление курьера возвращает ok true")
    def test_delete_courier_returns_ok_true(self, courier_client, registered_courier_with_id):
        response = courier_client.delete(registered_courier_with_id["id"])
        assert response.status_code == STATUS_CODE_OK
        assert response.json() == {"ok": True}

    @allure.title("Удаление курьера с несуществующим id возвращает ошибку")
    def test_delete_courier_with_nonexistent_id_returns_error_status(self, courier_client):
        response = courier_client.delete(999999999)
        assert response.status_code == STATUS_CODE_NOT_FOUND
        assert "message" in response.json()

    @allure.title("Запрос удаления без id курьера возвращает ошибку")
    def test_delete_courier_without_id_returns_error_status(self, courier_client):
        response = courier_client.delete("")
        assert response.status_code == STATUS_CODE_NOT_FOUND
        assert "message" in response.json()
