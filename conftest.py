import requests
import pytest
from urls import BASE_URL
from datasets import *

@pytest.fixture
def create_user():
    payload = new_user_credentials
    response = requests.post(f'{BASE_URL}/api/auth/register', data=payload)
    return {
        "response" : response
    }

@pytest.fixture
def delete_user():
    def _delete(access_token):
        headers = {"Authorization": access_token}  
        response = requests.delete(f'{BASE_URL}/api/auth/user', headers=headers)
        return response
    return _delete

@pytest.fixture()
def create_order():
    def _create_order(ingredients, access_token):
        headers = {"Authorization": access_token}
        order_payload = {"ingredients": ingredients}
        response = requests.post(f'{BASE_URL}/api/orders', headers=headers, json=order_payload)
        return response
    return _create_order



