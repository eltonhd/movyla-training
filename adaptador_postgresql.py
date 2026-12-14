"""Adaptador experimental DB-API. Nao ativado no Flask."""
from postgresql_homologacao import conectar_postgresql, converter_parametros_sqlite


class CursorPostgresql:
    def __init__(self, cursor):
        self._cursor = cursor

    def execute(self, sql, parametros=None):
        if parametros is None:
            self._cursor.execute(converter_parametros_sqlite(sql))
        else:
            # Escape literal percent signs before introducing psycopg markers.
            comando = converter_parametros_sqlite(sql.replace("%", "%%"))
            self._cursor.execute(comando, parametros)
        return self

    def fetchone(self):
        return self._cursor.fetchone()

    def fetchall(self):
        return self._cursor.fetchall()

    def __iter__(self):
        return iter(self._cursor)

    @property
    def rowcount(self):
        return self._cursor.rowcount

    def close(self):
        self._cursor.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


class ConexaoPostgresql:
    def __init__(self, conn):
        self._conn = conn

    def cursor(self):
        return CursorPostgresql(self._conn.cursor())

    def execute(self, sql, parametros=None):
        cursor = self.cursor()
        try:
            return cursor.execute(sql, parametros)
        except Exception:
            cursor.close()
            raise

    def commit(self):
        self._conn.commit()

    def rollback(self):
        self._conn.rollback()

    def close(self):
        self._conn.close()


def conectar_adaptador_teste(url):
    return ConexaoPostgresql(conectar_postgresql(url))
