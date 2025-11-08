
new_user_credentials = {
    "email": "ninja@yandex.ru",
    "password": "1234b",
    "name": "Ninja"
}

empty_authorization_fields = [
{
    "email": "ninja@yandex.ru",
    "password": "1234b",
    "name": ""
},
{
"email": "ninja@yandex.ru",
    "password": "",
    "name": "Ninja"
},
{
"email": "",
    "password": "1234b",
    "name": "Ninja"
}
]

incorrect_email = {
    "email": "wrong_email@yandex.ru", 
    "password": new_user_credentials["password"]  
    }

incorrect_password = {
    "email": new_user_credentials["email"], 
    "password": "wrong_password1234b" 
    }

updated_user_data = {
    "name": "new Ninja",
    "email": "new_email_ninja@yandex.ru",
    "password": "new_password1234b" 
    }

ingredients_for_order = {
    "ingredients": [
        "61c0c5a71d1f82001bdaaa6d",  
        "61c0c5a71d1f82001bdaaa6f"   
        ]
    }

order_without_ingredients = {
    "ingredients": [  
        ]
    }

incorrect_ingredient_hash = {
    "ingredients": [
        "61c0c5a71d1f82001bdaaa6d6d",  
        "61c0c5a71d1f82001bdaaa6f6f"   
        ]
    }

ingredients = [
    "61c0c5a71d1f82001bdaaa6d",  
    "61c0c5a71d1f82001bdaaa6f"   
    ]
