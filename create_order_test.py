# Першин Богдан, 39-я когорта, Финальный проект. Инженер по тестированию плюс

import sender_stand_request


def test_create_and_get_order():
    #Тестируем создание заказа и получение его по трек-номеру.
    create_response = sender_stand_request.create_order()
    assert create_response.status_code == 201

    track_number = create_response.json()["track"]
    assert track_number is not None

    get_response = sender_stand_request.get_order_by_track(track_number)
    assert get_response.status_code == 200
