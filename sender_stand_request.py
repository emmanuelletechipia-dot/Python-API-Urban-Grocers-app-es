import requests
import configuration
import data


def post_new_user(body):
   return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                        json=body,
                        headers=data.headers)




def post_new_client(kit_body, autorizacion):
   current_header=data.headers.copy()
   current_header["Authorization"]="Bearer " + autorizacion
   return requests.post(configuration.URL_SERVICE + configuration.KITS_PATH,
                        json=kit_body,
                        headers=current_header)


response = post_new_user(data.user_body)
auth_token=response.json()["authToken"]
response = post_new_client(data.kit_body, auth_token)



#Emmanuel Letechipia Padilla grupo:83