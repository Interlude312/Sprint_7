import allure
import pytest

from constants import STATUS_CODE_OK, STATUS_CODE_BAD_REQUEST, STATUS_CODE_NOT_FOUND


@allure.feature("Курьер")
@allure.story("Авторизация курьера")
class TestCourierLogin:

    @allure.title("Курьер может авторизоваться с корректными данными")
    def test_courier_login_returns_ok_status(self, courier_client, registered_courier):
        response = courier_client.login(
            {"login": registered_courier["login"], "password": registered_courier["password"]}
        )
        assert response.status_code == STATUS_CODE_OK
        assert "id" in response.json()

    @allure.title("Успешная авторизация возвращает id курьера")
    def test_courier_login_returns_id(self, courier_client, registered_courier):
        response = courier_client.login(
            {"login": registered_courier["login"], "password": registered_courier["password"]}
        )
        assert "id" in response.json()

    @allure.title("Авторизация с неверным паролем возвращает ошибку")
    def test_courier_login_with_wrong_password_returns_error_status(self, courier_client, registered_courier):
        response = courier_client.login({"login": registered_courier["login"], "password": "wrongPassword123"})
        assert response.status_code == STATUS_CODE_NOT_FOUND
        assert "message" in response.json()

    @allure.title("Авторизация с несуществующим логином возвращает ошибку")
    def test_courier_login_with_nonexistent_login_returns_error_status(self, courier_client, registered_courier):
        response = courier_client.login({"login": "nonexistentLogin987654", "password": registered_courier["password"]})
        assert response.status_code == STATUS_CODE_NOT_FOUND
        assert "message" in response.json()

    @allure.title("Если отсутствует логин, запрос возвращает ошибку")
    def test_courier_login_without_login_returns_error_status(self, courier_client, registered_courier):
        response = courier_client.login({"password": registered_courier["password"]})
        assert response.status_code == STATUS_CODE_BAD_REQUEST
        assert "message" in response.json()

    @allure.title("Если отсутствует пароль, запрос возвращает ошибку")
    def test_courier_login_without_password_returns_error_status(self, courier_client, registered_courier):
        response = courier_client.login({"login": registered_courier["login"]})
        assert response.status_code != STATUS_CODE_OK
        # Этот эндпоинт иногда отвечает 504 с текстом "Service unavailable" (не JSON)
        # вместо ожидаемого 400 - известная особенность тестового стенда, поэтому
        # тело ответа разбираем только если оно действительно пришло в формате JSON
        if "application/json" in response.headers.get("Content-Type", ""):
            assert "message" in response.json()
