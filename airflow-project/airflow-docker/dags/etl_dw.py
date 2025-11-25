from extract import extract_dim_produto, extract_dim_cliente, extract_dim_territorio, extract_fact_sales
from transform import transform_dim_produto, transform_dim_cliente, transform_dim_territorio, transform_fato_venda
from load import load_dim, load_fato_venda
from utils import get_engine_dw
from sqlalchemy import text

def run_etl():
    # EXTRAÇÃO
    df_prod = extract_dim_produto()
    df_cli = extract_dim_cliente()
    df_ter = extract_dim_territorio()
    df_fact = extract_fact_sales()

    # TRANSFORMAÇÃO
    dim_prod = transform_dim_produto(df_prod)
    dim_cli = transform_dim_cliente(df_cli)
    dim_ter = transform_dim_territorio(df_ter)

    # CARGA DAS DIMENSÕES
    engine_dw = get_engine_dw()
    load_dim(dim_prod, 'dim_produto', engine_dw)
    load_dim(dim_cli, 'dim_cliente', engine_dw)
    load_dim(dim_ter, 'dim_territorio', engine_dw)

    # MAPEAR IDs para fato
    conn = engine_dw.connect()

    result = conn.execute(text("SELECT produto_natural_id, produto_id_dim FROM dim_produto"))
    map_prod = {row[0]: row[1] for row in result}

    result = conn.execute(text("SELECT cliente_natural_id, cliente_id_dim FROM dim_cliente"))
    map_cli = {row[0]: row[1] for row in result}

    result = conn.execute(text("SELECT territorio_id_dim FROM dim_territorio"))
    map_ter = {row[0]: row[0] for row in result}

    conn.close()

    # TRANSFORMAR E CARREGAR FATO
    fato_venda = transform_fato_venda(df_fact, map_prod, map_cli, map_ter)
    load_fato_venda(fato_venda, engine_dw)

if __name__ == '__main__':
    run_etl()