# Першин Богдан, 39-я когорта, Финальный проект. Инженер по тестированию плюс

import configuration

import data

import requests

def create_order():
    response = requests.post(
        configuration.URL_SERVICE + configuration.CREATE_ORDER,
        json=data.order_body,
        headers=data.headers
    )
    return response

def get_order_by_track(track_number):
    response = requests.get(
        configuration.URL_SERVICE + configuration.GET_ORDER,
        params={'t': track_number}
    )
    return response

def test_create_and_get_order():
    create_response = create_order()

    assert create_response.status_code == 201

    track_number = create_response.json()["track"]
    assert track_number is not None

    get_response = get_order_by_track(track_number)

    assert get_response.status_code == 200

