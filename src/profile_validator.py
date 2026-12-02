users = [
    {"id": 1, "username": "maina_franklin", "settings": {"notifications": True}},
    {"id": 2, "username": "maina_franklin"},
    {"id": 3, "username": "Albert_Camus", "settings": {}},
]


def is_notified(user):
    settings = user.get("settings") or {}
    return settings.get("notifications", False)


for user in users:
    print(f"{user['username']} is notified: {is_notified(user)}")