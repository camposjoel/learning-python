###
# Sentencia match, introducida en Python 3.10, es una forma de realizar un control de flujo basado en patrones.
# Es similar a un switch-case en otros lenguajes, pero es más poderosa y flexible.
###

def http_error(status):
    match status:
        case 400:
            return "Bad request"
        case 401 | 402 | 403:
            return "Not allowed"
        case 404:
            return "Not found"
        case 418:
            return "I'm a teapot"
        case _:
            return "Something's wrong with the internet"

print(http_error(400))  # Output: Bad request
print(http_error(401))  # Output: Not allowed
print(http_error(404))  # Output: Not found
print(http_error(418))  # Output: I'm a teapot
print(http_error(500))  # Output: Something's wrong with the internet
        