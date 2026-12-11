import requests


tatget_url = "https://www.tiobe.com/tiobe-index"

req=requests.get(tatget_url)
 

print(req.text)
