# transform.py
import pandas as pd
def transform_dim_produto(df):
    df = df.rename(columns={
        'ProductID': 'produto_natural_id',
        'nome_produto': 'nome_produto',
        'categoria': 'categoria',
        'subcategoria': 'subcategoria',
        'Color': 'cor',
        'Size': 'tamanho',
        'Weight': 'peso',
        'Class': 'classe_produto',
        'Style': 'estilo'
    })
    df = df.drop_duplicates(subset=['produto_natural_id'])
    return df[['produto_natural_id', 'nome_produto', 'categoria', 'subcategoria',
               'cor', 'tamanho', 'peso', 'classe_produto', 'estilo']]

def transform_dim_cliente(df):
    df = df.rename(columns={
        'cliente_id': 'cliente_natural_id',
        'AccountNumber': 'conta',
        'CustomerType': 'tipo_cliente',
        'estado_nome': 'estado',
        'pais': 'pais'
    })
    df = df.drop_duplicates(subset=['cliente_natural_id'])
    return df[['cliente_natural_id', 'conta', 'tipo_cliente', 'estado', 'pais']]

def transform_dim_territorio(df):
    df = df.rename(columns={
        'TerritoryID': 'territorio_id_dim',
        'nome_territorio': 'nome_territorio',
        'pais': 'pais'
    })
    df['codigo_regiao'] = df['territorio_id_dim']
    df = df.drop_duplicates(subset=['territorio_id_dim'])
    return df[['territorio_id_dim', 'nome_territorio', 'pais', 'codigo_regiao']]

def transform_fato_venda(df, map_prod, map_cli, map_ter):
    df['produto_id_dim'] = df['ProductID'].map(map_prod)
    df['cliente_id_dim'] = df['CustomerID'].map(map_cli)
    df['territorio_id_dim'] = df['TerritoryID'].map(map_ter)

    df = df.rename(columns={
        'quantidade': 'quantidade',
        'preco_unitario': 'preco_unitario',
        'valor_total': 'valor_total',
        'OrderDate': 'tempo_inicial',
        'ShipDate': 'tempo_envio'
    })

    return df[['produto_id_dim', 'cliente_id_dim', 'territorio_id_dim',
               'quantidade', 'preco_unitario', 'valor_total',
               'tempo_inicial', 'tempo_envio']]