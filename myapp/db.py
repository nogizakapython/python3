import pyodbc
from pathlib import Path

# app.pyと同じ場所のaccdb

DB = Path(__file__).with_name("sample.accdb")

CONN_STR = (
    r"DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};"
    rf"DBQ={DB}"
)

def get_conn():
    return pyodbc.connect(CONN_STR)

