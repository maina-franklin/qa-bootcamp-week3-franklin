user = {"name": "Franklin", "role": "QA", "active": True}
print(user["name"])
print(user.get("email"))
print(user.get("email", "not set"))
user["email"] = "mainafranklin999@gmail.com"
user["role"] = "SDET"
del user["active"]
for k, v in user.items():
    print(f"{k}: {v}")