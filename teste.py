import requests

header = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI2IiwiZXhwIjoxNzczMzE2MzE3fQ.XAXq-u1715-5s96KDfQPXWteyqBIvETAOpmnMlvMx7Q"

}

requisicao = requests.get("http://127.0.0.1:8000/auth/refresh", headers=header)
print(requisicao)
print(requisicao.json())