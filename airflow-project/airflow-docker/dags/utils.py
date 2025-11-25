from sqlalchemy import create_engine

def get_engine_awmysql():
    # Conexão para o banco fonte awMySQL
    return create_engine('mysql+mysqlconnector://root:lo1203@localhost:3306/adventureworks')

def get_engine_dw():
    # Conexão para o banco de Data Warehouse (schema DW)
    return create_engine('mysql+mysqlconnector://root:lo1203@localhost:3306/datawherehouse')