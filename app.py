"""
Aplicação de login com SQL Injection intencional.
Criada para fins educativos — NÃO use em produção.
"""

import sqlite3

def setup_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    conn.execute("INSERT INTO users VALUES (1, 'admin', 'secret123')")
    conn.execute("INSERT INTO users VALUES (2, 'alice', 'alicepass')")
    conn.commit()
    return conn

# Vulnerável de propósito: a query é montada juntando o que a pessoa digitou.
def login_vulnerable(conn, username, password):
    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
    print(f"[DEBUG] Query executada: {query}")
    cursor = conn.execute(query)
    return cursor.fetchone()

def login_safe(conn, username, password):
    cursor = conn.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password),
    )
    return cursor.fetchone()

if __name__ == "__main__":
    conn = setup_db()

    print("=== Versão vulnerável ===")
    # Login normal funciona
    result = login_vulnerable(conn, "admin", "secret123")
    print(f"Login normal: {result}")

    # SQL Injection: senha ' OR '1'='1 bypassa autenticação
    result = login_vulnerable(conn, "admin", "' OR '1'='1")
    print(f"Login com injeção: {result}")

    print("\n=== Versão corrigida ===")
    result = login_safe(conn, "admin", "secret123")
    print(f"Login normal: {result}")

    result = login_safe(conn, "admin", "' OR '1'='1")
    print(f"Tentativa de injeção: {result}")
