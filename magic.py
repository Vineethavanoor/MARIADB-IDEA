"""
ipymariadb.magic
Simple IPython magics for MariaDB:
- %mariadb_connect host=... user=... password=... database=...
- %%mariadb runs SQL and returns pandas.DataFrame
"""
from IPython.core.magic import register_line_magic, register_cell_magic, needs_local_scope
import mariadb
import pandas as pd
import shlex
import time

_CONNECTIONS = {}

def parse_kv(line):
    args = {}
    for token in shlex.split(line):
        if "=" in token:
            k,v = token.split("=",1)
            args[k]=v
    return args

@register_line_magic
def mariadb_connect(line):
    """Open and store a named connection. Usage:
    %mariadb_connect name=local user=root password=pass host=localhost database=test
    """
    params = parse_kv(line)
    name = params.pop("name", "default")
    if name in _CONNECTIONS:
        return f"connection '{name}' already exists"
    conn = mariadb.connect(**params)
    _CONNECTIONS[name] = conn
    return f"connected as '{name}'"

@register_cell_magic
@needs_local_scope
def mariadb(line, cell, local_ns=None):
    """Run SQL and return a pandas DataFrame.
    Usage:
    %%mariadb --conn name=default
    SELECT * FROM users;
    """
    params = parse_kv(line)
    conn_name = params.get("conn","default")
    # allow passing direct connection params inline
    if conn_name not in _CONNECTIONS and any(k in line for k in ("user=","host=","password=","database=")):
        conn_params = parse_kv(line)
        conn = mariadb.connect(**conn_params)
    else:
        conn = _CONNECTIONS.get(conn_name)
        if conn is None:
            raise RuntimeError("connection not found; use %mariadb_connect or pass connection params")
    cur = conn.cursor()
    t0 = time.time()
    cur.execute(cell)
    try:
        cols = [d[0] for d in cur.description] if cur.description else []
    except Exception:
        cols = []
    rows = cur.fetchall()
    df = pd.DataFrame(rows, columns=cols) if cols else pd.DataFrame(rows)
    # if local scope requested to store result
    if local_ns is not None:
        local_ns["_mariadb_result"] = df
    elapsed = (time.time()-t0)*1000
    print(f"Returned {len(df)} rows in {elapsed:.1f} ms")
    return df
