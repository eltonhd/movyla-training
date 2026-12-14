"""Selecao explicita do banco; PostgreSQL restrito a homologacao."""
import os
import sqlite3
from postgresql_homologacao import conectar_postgresql


def conectar_movyla():
    backend = os.environ.get("MOVYLA_BANCO", "sqlite")
    if backend == "sqlite":
        conn = sqlite3.connect(os.environ.get("DATABASE_PATH", "meutreino.db"))
        conn.row_factory = sqlite3.Row
        return conn
    if backend != "postgresql":
        raise RuntimeError("MOVYLA_BANCO invalido")
    if os.environ.get("MOVYLA_AMBIENTE") != "homologacao":
        raise RuntimeError("PostgreSQL permitido somente na homologacao")
    # Activation remains blocked until the application SQL is fully migrated.
    raise RuntimeError("PostgreSQL ainda nao liberado para o aplicativo")


def conectar_postgresql_teste(url):
    """Conexao explicita para testes isolados, sem alterar o backend Flask."""
    return conectar_postgresql(url)
