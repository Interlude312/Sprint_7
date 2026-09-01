import allure
import pytest

from constants import STATUS_CODE_CREATED, STATUS_CODE_BAD_REQUEST, STATUS_CODE_CONFLICT


@allure.feature("Курьер")
@allure.story("Создание курьера")
class TestCreateCourier:

    @allure.title("Можно создать курьера с обязательными полями")
    def test_create_courier_returns_created_status(self, courier_client, courier_for_creation):
        response = courier_client.create(courier_for_creation)
        assert response.status_code == STATUS_CODE_CREATED
        assert response.json() == {"ok": True}

    @allure.title("Успешный запрос создания курьера возвращает ok true")
    def test_create_courier_returns_ok_true(self, courier_client, courier_for_creation):
        response = courier_client.create(courier_for_creation)
        assert response.status_code == STATUS_CODE_CREATED
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух полностью одинаковых курьеров")
    def test_create_duplicate_courier_returns_conflict_status(self, courier_client, courier_for_creation):
        courier_client.create(courier_for_creation)
        response = courier_client.create(courier_for_creation)
        assert response.status_code == STATUS_CODE_CONFLICT
        assert "message" in response.json()

    @allure.title("Нельзя создать курьера с логином, который уже используется")
    def test_create_courier_with_existing_login_returns_conflict_status(self, courier_client, courier_for_creation):
        courier_client.create(courier_for_creation)
        courier_with_same_login = dict(courier_for_creation, password="anotherPassword123", firstName="AnotherName")
        response = courier_client.create(courier_with_same_login)
        assert response.status_code == STATUS_CODE_CONFLICT
        assert "message" in response.json()

    @allure.title("Ответ о существующем логине содержит сообщение об ошибке")
    def test_create_courier_with_existing_login_returns_message(self, courier_client, courier_for_creation):
        courier_client.create(courier_for_creation)
        response = courier_client.create(courier_for_creation)
        assert response.status_code == STATUS_CODE_CONFLICT
        assert "message" in response.json()

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    @allure.title("Если обязательного поля нет, запрос возвращает ошибку")
    def test_create_courier_without_required_field_returns_bad_request(
        self, courier_client, courier_for_creation, missing_field
    ):
        payload = dict(courier_for_creation)
        payload.pop(missing_field)
        response = courier_client.create(payload)
        assert response.status_code == STATUS_CODE_BAD_REQUEST
        assert "message" in response.json()

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    @allure.title("Ответ об отсутствующем обязательном поле содержит сообщение об ошибке")
    def test_create_courier_without_required_field_returns_message(
        self, courier_client, courier_for_creation, missing_field
    ):
        payload = dict(courier_for_creation)
        payload.pop(missing_field)
        response = courier_client.create(payload)
        assert response.status_code == STATUS_CODE_BAD_REQUEST
        assert "message" in response.json()
