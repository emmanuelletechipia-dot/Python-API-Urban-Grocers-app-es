import data
import sender_stand_request

def get_kit_body(kit_name):
   current_kit_body = data.kit_body.copy()
   current_kit_body["name"] = kit_name
   return current_kit_body

def get_new_user_token():
   response= sender_stand_request.post_new_user(data.user_body)
   return response.json()["authToken"]


def positive_assert(kit_body):#Pruebas Positivas
   response = sender_stand_request.post_new_client(
      kit_body,
      get_new_user_token()
   )
   assert response.status_code == 201
   assert kit_body["name"] == response.json()["name"]

def negative_assert(kit_body):#Pruebas Negativas
   response = sender_stand_request.post_new_client(
      kit_body,
      get_new_user_token()
   )
   assert response.status_code == 400

def test_1():#prueba 1 el numero de caracteres es "1" en el campo name del kitbody
   current_kit_body = get_kit_body("E")
   positive_assert(current_kit_body)

def test_2():#prueba 1 el numero de caracteres "511" en el campo name del kitbody
   current_kit_body = get_kit_body("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabC")
   positive_assert(current_kit_body)

def test_3():#prueba 3 "vacio" en el campo name del kitbody
   current_kit_body = get_kit_body("")
   negative_assert(current_kit_body)

def test_4():#prueba 4 el numero de caracteres es "512" en el campo name del kitbody
   current_kit_body = get_kit_body("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcD")
   negative_assert(current_kit_body)

def test_5():#prueba 5 el tipo de caracteres es "caracteres especiales" en el campo name del kitbody
   current_kit_body = get_kit_body("№%@")
   positive_assert(current_kit_body)

def test_6():  # prueba 6 se permiten "espacios" en el campo name del kitbody
   current_kit_body = get_kit_body("A Aaa ")
   positive_assert(current_kit_body)

def test_7():  # prueba 7 se permiten "numeros" en el campo name del kitbody
   current_kit_body = get_kit_body("123")
   positive_assert(current_kit_body)

def test_8():  # prueba 8 no se permiten no tener nada en el kitbody
   current_kit_body = {}
   negative_assert(current_kit_body)

def test_9():  # prueba 9 se permiten un tipo diferente de datos en el campo name del kitbody
   current_kit_body = get_kit_body(123)
   negative_assert(current_kit_body)

#Emmanuel Letechipia Padilla grupo:83