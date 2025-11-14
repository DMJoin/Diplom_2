import pytest 
import requests
import allure
from datasets import *
from urls import BASE_URL, ORDERS_ENDPOINT
from message import *

class TestCreateOrder:

    @allure.title('Успешное создание заказа с ингредиентами авторизованным пользователем')
    def test_create_order_with_ingredients_autorized_user_success(self, create_user, delete_user):
        user_response = create_user["response"]
        user_text = user_response.json() 
        access_token = user_text["accessToken"]
        payload = ingredients_for_order
        headers = {"Authorization": access_token}
        response = requests.post(f'{BASE_URL}/{ORDERS_ENDPOINT}', headers=headers, json=payload)
        response_text = response.json()
        assert response.status_code == 200
        assert response_text["success"] == True
        assert response_text["name"] == BURGER_IMMORTAL
        assert response_text["order"]["ingredients"][0]["name"] == BUN_R2_D3
        assert response_text["order"]["ingredients"][1]["name"] == MEAT_PROTOSTOMIA
        delete_user(access_token)

    @allure.title('Успешное создание заказа с ингредиентами неавторизованным пользователем')
    def test_create_order_with_ingredients_unautorized_user_success(self):
        response = requests.post(f'{BASE_URL}/{ORDERS_ENDPOINT}', json=ingredients_for_order)
        response_text = response.json()
        assert response.status_code == 200
        assert response_text["success"] == True
        assert response_text["name"] == BURGER_IMMORTAL

    @allure.title("Невозможно создать заказ без ингредиентов")
    def test_create_order_without_ingredients_fails(self, create_user, delete_user):
        user_response = create_user["response"]
        user_text = user_response.json()
        access_token = user_text["accessToken"]
        payload = order_without_ingredients
        headers = {"Authorization": access_token}
        response = requests.post(f'{BASE_URL}/{ORDERS_ENDPOINT}', headers=headers, json=payload)
        response_text = response.json()
        assert response.status_code == 400
        assert response_text["success"] == False
        assert EEROR_WITHOUT_INGREDIENTS in response_text["message"] 
        delete_user(access_token)

    @allure.title('Невозможно создать заказ с неверным хешем ингредиентов')
    def test_create_order_without_hash_fails(self, create_user, delete_user):
        user_response = create_user["response"]
        user_text = user_response.json()
        access_token = user_text["accessToken"]
        payload = incorrect_ingredient_hash
        headers = {"Authorization": access_token}
        response = requests.post(f'{BASE_URL}/{ORDERS_ENDPOINT}', headers=headers, json=payload)
        assert response.status_code == 500
        assert "Internal Server Error" in response.text
        delete_user(access_token)



