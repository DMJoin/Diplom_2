import pytest 
import requests
import allure
from urls import BASE_URL, ORDERS_ENDPOINT
from datasets import *
from message import *

class TestReceiptOrdersUser:

    @allure.title('Успешное получение заказов для авторизованного пользователя')
    def test_receipt_orders_authorized_user_success(self, create_user, delete_user, create_order):
        user_response = create_user["response"]
        user_text = user_response.json() 
        access_token = user_text["accessToken"]
        create_order(ingredients, access_token)
        headers = {"Authorization": access_token}
        response = requests.get(f'{BASE_URL}/{ORDERS_ENDPOINT}', headers=headers)
        response_text = response.json()
        assert response.status_code == 200 
        assert response_text["success"] == True
        assert len(response_text["orders"]) > 0
        assert "orders" in response_text
        delete_user(access_token)

    @allure.title('Невозможно получить список заказов для неавторизованного пользователя')
    def test_receipt_orders_unauthorized_user_fails(self, create_user, delete_user, create_order):
        user_response = create_user["response"]
        user_text = user_response.json() 
        access_token = user_text["accessToken"]
        create_order(ingredients, access_token)
        response = requests.get(f'{BASE_URL}/{ORDERS_ENDPOINT}')
        response_text = response.json()
        assert response.status_code == 401
        assert response_text["success"] == False
        assert ERROR_UNAUTORIZED_USER in response_text["message"]
        delete_user(access_token)
