import logging

logging.basicConfig(
    filename="actividad.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def login(usuario):
    if usuario:
        logging.info(f"Usuario {usuario} inició sesión")
    else:
        logging.warning("Intento de login sin usuario")

def error_sistema():
    try:
        1 / 0
    except Exception as e:
        logging.error(f"Error crítico: {e}")

usuario = input("Usuario: ")
login(usuario)
error_sistema()

print("Actividad registrada en actividad.log")
