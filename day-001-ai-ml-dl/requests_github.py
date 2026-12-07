import requests

def call():
        res = requests.get("https://api.github.com/users/cjain28")
        print(f"{res.status_code}")
        if res.status_code == 200:
                return res.json()

c = call()
print(c.get("public_repos", 0))