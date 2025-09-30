# Example pattern: using MariaDB as a document store retriever
# This is a pattern example — adapt to your LangChain version / LLM of choice.
import mariadb
import pandas as pd

def fetch_documents(conn_params, query, limit=10):
    conn = mariadb.connect(**conn_params)
    cur = conn.cursor()
    cur.execute(query)
    rows = cur.fetchall()
    cols = [d[0] for d in cur.description]
    df = pd.DataFrame(rows, columns=cols)
    # transform rows into text documents for LLM retrieval
    docs = df.apply(lambda r: dict(r), axis=1).to_list()
    return docs

if __name__ == '__main__':
    params = {"user":"root","password":"pass","host":"localhost","database":"test"}
    print(fetch_documents(params, "SELECT id, content FROM documents LIMIT 5"))
