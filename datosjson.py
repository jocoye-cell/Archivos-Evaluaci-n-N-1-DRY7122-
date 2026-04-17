import json

# Abrir el archivo myfile.json y asignarlo a la variable json_file
with open('myfile.json', 'r') as json_file:
    
    # Utilizar json.load para cargar el archivo en el objeto ourjson
    ourjson = json.load(json_file)

# Imprimir el valor del token (usando la clave exacta: access_token)
print("Token de acceso: " + ourjson['access_token'])

# Imprimir el tiempo que queda antes de que caduque (expires_in)
print("Tiempo para caducidad (segundos): " + str(ourjson['expires_in']))
