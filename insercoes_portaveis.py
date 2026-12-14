"""Insercao portavel com retorno explicito do identificador."""
import sqlite3

from postgresql_homologacao import converter_parametros_sqlite


def inserir_com_id(cursor, sql, parametros):
    if isinstance(cursor, sqlite3.Cursor):
        cursor.execute(sql, parametros)
        return cursor.lastrowid
    comando = converter_parametros_sqlite(sql.strip().rstrip(";"))
    cursor.execute(comando + " RETURNING id", parametros)
    return cursor.fetchone()[0]
