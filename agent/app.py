"""Exemplo educacional de cadastro e autenticação com hash de senha seguro e SQL parametrizado."""

from contextlib import contextmanager
import hashlib
import hmac
import os
import sqlite3

DB_PATH = "banco_de_dados.db"
PBKDF2_ITERATIONS = 600_000


@contextmanager
def _conectar(db_path: str = DB_PATH):
    """Abre conexão com o SQLite, garante commit/rollback e fecha ao sair."""
    conexao = sqlite3.connect(db_path)
    try:
        yield conexao
        conexao.commit()
    except Exception:
        conexao.rollback()
        raise
    finally:
        conexao.close()


def _gerar_hash_senha(senha: str, salt: bytes) -> bytes:
    """Deriva o hash da senha usando PBKDF2-HMAC-SHA256."""
    return hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, PBKDF2_ITERATIONS)


def criar_tabela(db_path: str = DB_PATH) -> None:
    """Cria a tabela de usuários caso ainda não exista."""
    with _conectar(db_path) as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                salt BLOB NOT NULL,
                password_hash BLOB NOT NULL
            )
        """)


def cadastrar_usuario(usuario: str, senha: str, db_path: str = DB_PATH) -> None:
    """Cadastra um usuário armazenando salt aleatório e hash derivado da senha."""
    if not usuario or not senha:
        raise ValueError("Usuário e senha são obrigatórios.")

    salt = os.urandom(16)
    password_hash = _gerar_hash_senha(senha, salt)

    with _conectar(db_path) as conexao:
        conexao.execute(
            "INSERT INTO usuarios (username, salt, password_hash) VALUES (?, ?, ?)",
            (usuario, salt, password_hash),
        )


def autenticar_usuario(usuario: str, senha: str, db_path: str = DB_PATH) -> bool:
    """Verifica as credenciais usando comparação em tempo constante."""
    if not usuario or not senha:
        return False

    with _conectar(db_path) as conexao:
        registro = conexao.execute(
            "SELECT salt, password_hash FROM usuarios WHERE username = ?",
            (usuario,),
        ).fetchone()

    if registro is None:
        return False

    salt, hash_salvo = registro
    hash_calculado = _gerar_hash_senha(senha, salt)
    return hmac.compare_digest(hash_calculado, hash_salvo)
