import requests

url = "http://localhost:9253/search"

params = {
    "q": "pydantic ai version 0.0.1",
    "format": "html"
}

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}

r = requests.get(url, params=params, headers=headers)

print(r.status_code)
print(r.text[:500])