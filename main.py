from fastapi import FastAPI
from sqlalchemy import create_engine, text
import os

app = FastAPI()
# Example DSN: mariadb+mariadbconnector://user:password@host:3306/dbname
DB_URL = os.environ.get("DATABASE_URL", "mysql+pymysql://root:pass@localhost/test")
engine = create_engine(DB_URL, pool_pre_ping=True)

@app.get("/users")
def list_users(limit: int = 10):
    with engine.connect() as conn:
        rs = conn.execute(text("SELECT id, name, email FROM users LIMIT :l"), {"l": limit})
        rows = [dict(r) for r in rs]
    return {"count": len(rows), "users": rows}
