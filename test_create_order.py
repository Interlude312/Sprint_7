import allure
import pytest

from constants import (
    STATUS_CODE_CREATED,
    COLOR_BLACK,
    COLOR_GREY,
    COLOR_BLACK_AND_GREY,
    COLOR_NOT_SPECIFIED,
)


@allure.feature("Заказ")
@allure.story("Создание заказа")
class TestCreateOrder:

    @pytest.mark.parametrize(
        "color",
        [COLOR_BLACK, COLOR_GREY, COLOR_BLACK_AND_GREY, COLOR_NOT_SPECIFIED],
        ids=["black", "grey", "black_and_grey", "not_specified"],
    )
    @allure.title("Заказ создаётся с любым набором цветов и возвращает код 201")
    def test_create_order_with_color_returns_created_status(self, order_factory, color):
        response = order_factory(color)
        assert response.status_code == STATUS_CODE_CREATED
        assert "track" in response.json()

    @pytest.mark.parametrize(
        "color",
        [COLOR_BLACK, COLOR_GREY, COLOR_BLACK_AND_GREY, COLOR_NOT_SPECIFIED],
        ids=["black", "grey", "black_and_grey", "not_specified"],
    )
    @allure.title("Тело ответа при создании заказа содержит track")
    def test_create_order_with_color_returns_track(self, order_factory, color):
        response = order_factory(color)
        assert "track" in response.json()
