# Peticiones Http

# 1. Sin dependencias externas (forma verbosa y nativa)
import urllib.request
import json

api_posts = "https://jsonplaceholder.typicode.com/posts"
response = urllib.request.urlopen(api_posts)
data = response.read()
json_data = json.loads(data.decode('utf-8'))
print(json_data)
response.close()

# 2. Con dependencia (instalar 'requests')
import requests
response = requests.get(api_posts)
print(response.json())