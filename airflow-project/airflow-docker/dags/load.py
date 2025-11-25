# load.py
from sqlalchemy import text
import pandas as pd

def load_dim(df, table_name, engine_dw):
    df.to_sql(name=table_name, con=engine_dw, if_exists='append', index=False)

def load_fato_venda(df, engine_dw):
    df.to_sql(name='fato_venda', con=engine_dw, if_exists='append', index=False)