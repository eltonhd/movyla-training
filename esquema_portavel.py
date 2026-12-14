"""Consulta de colunas sem depender de PRAGMA no PostgreSQL."""
import re
import sqlite3


def colunas_tabela(conn, tabela):
    if not re.fullmatch(r"[a-z_][a-z0-9_]*", tabela):
        raise ValueError("Nome de tabela invalido")
    if isinstance(conn, sqlite3.Connection):
        return {linha[1] for linha in conn.execute(f"PRAGMA table_info({tabela})")}
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT column_name FROM information_schema.columns "
            "WHERE table_schema = current_schema() AND table_name = %s",
            (tabela,),
        )
        return {linha[0] for linha in cursor.fetchall()}
