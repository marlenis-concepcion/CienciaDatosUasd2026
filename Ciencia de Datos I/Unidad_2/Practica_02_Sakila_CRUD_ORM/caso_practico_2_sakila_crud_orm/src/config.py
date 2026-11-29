from dataclasses import dataclass
import os
from typing import Optional


@dataclass(frozen=True)
# /****
# Configuracion inmutable para conectar con MySQL/Sakila.
# Lee variables de entorno para evitar contrasenas escritas en el codigo.
# ****/
class DatabaseConfig:
    host: str = os.getenv("SAKILA_DB_HOST", "localhost")
    user: str = os.getenv("SAKILA_DB_USER", "sakila_app")
    password: str = os.getenv("SAKILA_DB_PASSWORD", "")
    database: str = os.getenv("SAKILA_DB_NAME", "sakila")
    port: Optional[int] = int(os.environ["SAKILA_DB_PORT"]) if os.getenv("SAKILA_DB_PORT") else None   # None: MySQL default


DB_CONFIG = DatabaseConfig()
