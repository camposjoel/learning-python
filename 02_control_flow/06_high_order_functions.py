###
# High-Order Functions
###

# Example
def require_auth(func): # Usando una función como argumento
    def wrapper(user: str):
        if user.lower() == "admin":
            return func(user)
        else:
            return "Acceso denegado"
    return wrapper # Retornando una función

def admin_darshboard(user):
    return f"Bienvenido al panel de control, {user}"

auth_view_dashboard = require_auth(admin_darshboard)
print(auth_view_dashboard("admin"))
print(auth_view_dashboard("Invitado"))