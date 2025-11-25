from airflow import DAG 
from airflow.sdk import task 
from datetime import datetime 
import pandas as pd 

from extract import ( 
 extract_dim_produto, 
 extract_dim_cliente, 
 extract_dim_territorio, 
 extract_fact_sales 
 ) 

from transform import ( 
 transform_dim_produto, 
 transform_dim_cliente, 
 transform_dim_territorio, 
 transform_fato_venda 
 )
 
from load import (load_dim, load_fato_venda) 
from utils import (get_engine_dw) 
from sqlalchemy import text
with DAG( 
 dag_id="etl_olap_airflow3", 
 start_date=datetime(2024, 1, 1), 
 schedule="@daily", 
 catchup=False, 
 tags=["etl", "olap"], 
 ):
  # ================ 
  # # EXTRAÇÃO 
  # # ================ 
  @task 
  def extract_all(): 
    return { 
      "prod": extract_dim_produto().to_dict(), 
      "cli": extract_dim_cliente().to_dict(), 
      "ter": extract_dim_territorio().to_dict(), 
      "fact": extract_fact_sales().to_dict(), 
      } 
  # ================ 
  # # TRANSFORMAÇÃO 
  # # ================ 
  @task 
  def transform_all(data): 
   df_prod = pd.DataFrame(data["prod"]) 
   df_cli = pd.DataFrame(data["cli"]) 
   df_ter = pd.DataFrame(data["ter"]) 
   df_fact = pd.DataFrame(data["fact"]) 
   dim_prod = transform_dim_produto(df_prod) 
   dim_cli = transform_dim_cliente(df_cli) 
   dim_ter = transform_dim_territorio(df_ter) 
   return { 
     "dim_prod": dim_prod.to_dict(), 
     "dim_cli": dim_cli.to_dict(), 
     "dim_ter": dim_ter.to_dict(), 
     "df_fact": df_fact.to_dict(), 
     } 
  # ================ 
  # # LOAD DIMENSÕES 
  # # ================ 
  @task 
  def load_dimensions(data): 
   df_prod = pd.DataFrame(data["dim_prod"]) 
   df_cli = pd.DataFrame(data["dim_cli"]) 
   df_ter = pd.DataFrame(data["dim_ter"]) 
   engine_dw = get_engine_dw() 
   load_dim(df_prod, "dim_produto", engine_dw) 
   load_dim(df_cli, "dim_cliente", engine_dw) 
   load_dim(df_ter, "dim_territorio", engine_dw) 
   # ================ 
   # LOAD FATO 
   # # ================ 
  @task
  def load_fact(data_extract):
    df_fact = pd.DataFrame(data_extract["fact"])

    engine_dw = get_engine_dw()
    conn = engine_dw.connect()

    # Mapear IDs das dimensões
    map_prod = {
      row[0]: row[1] for row in conn.execute(text("SELECT produto_natural_id, produto_id_dim FROM dim_produto"))
    }
    map_cli = {
      row[0]: row[1] for row in conn.execute(text("SELECT cliente_natural_id, cliente_id_dim FROM dim_cliente"))
    }
    map_ter = {
      row[0]: row[0] for row in conn.execute(text("SELECT territorio_id_dim FROM dim_territorio"))
    }

    conn.close()

    fato = transform_fato_venda(df_fact, map_prod, map_cli, map_ter)
    load_fato_venda(fato, engine_dw)
# ORDEM DO FLUXO
  extracted = extract_all()
  transformed = transform_all(extracted)
  load_dimensions(transformed)
  load_fact(extracted)