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