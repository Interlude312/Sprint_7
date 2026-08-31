import pytest

from courier_api import CourierClient
from order_api import OrderClient
from data_generator import generate_courier_credentials
from order_data import build_order_payload
from constants import COLOR_BLACK


@pytest.fixture
def courier_client():
    return CourierClient()


@pytest.fixture
def order_client():
    return OrderClient()


@pytest.fixture
def courier_for_creation(courier_client):
    credentials = generate_courier_credentials()
    yield credentials
    login_response = courier_client.login(
        {"login": credentials["login"], "password": credentials["password"]}
    )
    courier_id = login_response.json().get("id") if login_response.status_code == 200 else None
    if courier_id is not None:
        courier_client.delete(courier_id)


@pytest.fixture
def registered_courier(courier_client, courier_for_creation):
    courier_client.create(courier_for_creation)
    return courier_for_creation


@pytest.fixture
def registered_courier_with_id(courier_client, registered_courier):
    login_response = courier_client.login(
        {"login": registered_courier["login"], "password": registered_courier["password"]}
    )
    courier_id = login_response.json()["id"]
    return {**registered_courier, "id": courier_id}


@pytest.fixture
def created_order_track(order_client):
    response = order_client.create(build_order_payload(color=COLOR_BLACK))
    track = response.json().get("track")
    yield track
    if track is not None:
        order_client.cancel(track)


@pytest.fixture
def order_factory(order_client):
    created_tracks = []

    def factory(color=None):
        response = order_client.create(build_order_payload(color=color))
        track = response.json().get("track")
        if track is not None:
            created_tracks.append(track)
        return response

    yield factory

    for track in created_tracks:
        order_client.cancel(track)


@pytest.fixture
def created_order(order_client, created_order_track):
    order_response = order_client.get_by_track(created_order_track)
    order = order_response.json()["order"]
    return {"track": created_order_track, "id": order["id"]}
