# extract.py
import pandas as pd
from utils import get_engine_awmysql

def extract_dim_produto():
    engine = get_engine_awmysql()
    sql = """
    SELECT p.ProductID, p.Name AS nome_produto,
           sc.ProductSubcategoryID, sc.Name AS subcategoria,
           c.ProductCategoryID, c.Name AS categoria,
           p.Color, p.Size, p.Weight, p.Class, p.Style
    FROM Product AS p
    LEFT JOIN ProductSubcategory AS sc
      ON p.ProductSubcategoryID = sc.ProductSubcategoryID
    LEFT JOIN ProductCategory AS c
      ON sc.ProductCategoryID = c.ProductCategoryID
    """
    return pd.read_sql(sql, engine)

def extract_dim_cliente():
    engine = get_engine_awmysql()
    # Ajuste esta query conforme seu awMySQL
    sql = """
    SELECT c.CustomerID AS cliente_id, c.AccountNumber,
           c.CustomerType, c.TerritoryID AS estado_id,
           sp.Name AS estado_nome, sp.CountryRegionCode AS pais
    FROM Customer AS c
    LEFT JOIN StateProvince AS sp
      ON c.TerritoryID = sp.StateProvinceID
    """
    return pd.read_sql(sql, engine)

def extract_dim_territorio():
    engine = get_engine_awmysql()
    sql = """
    SELECT TerritoryID, Name AS nome_territorio, CountryRegionCode AS pais FROM SalesTerritory
    """
    return pd.read_sql(sql, engine)

def extract_fact_sales():
    engine = get_engine_awmysql()
    sql = """
    SELECT soh.SalesOrderID, soh.OrderDate, soh.ShipDate,
           soh.TerritoryID, soh.CustomerID,
           sod.ProductID, sod.OrderQty AS quantidade,
           sod.UnitPrice AS preco_unitario,
           sod.LineTotal AS valor_total
    FROM SalesOrderHeader AS soh
    JOIN SalesOrderDetail AS sod
      ON soh.SalesOrderID = sod.SalesOrderID
    """
    return pd.read_sql(sql, engine)