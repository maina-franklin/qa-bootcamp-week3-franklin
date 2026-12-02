def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

def total(price, qty):
    return price * qty

print(greet("Franklin"))
print(greet("Franklin", "Welcome back"))
print("Total:", total(25.0, 3))