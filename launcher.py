import getpass
from open_aronium import open_aronium


def validate_credentials(username: str, password: str) -> bool:
    """Very basic credential validation example."""
    return username == "admin" and password == "secret"


def main():
    username = input("Usuario: ")
    password = getpass.getpass("Contraseña: ")

    if validate_credentials(username, password):
        print("Credenciales correctas. Iniciando Aronium...")
        open_aronium()
    else:
        print("Credenciales inválidas.")


if __name__ == "__main__":
    main()
