use datawherehouse;

Create table dim_territorio(
territorio_id_dim INT AUTO_INCREMENT PRIMARY KEY,
nome_territorio VARCHAR(100),
pais VARCHAR(100),
codigo_regiao VARCHAR(20)
);

CREATE TABLE dim_produto (
    produto_id_dim INT AUTO_INCREMENT PRIMARY KEY,
    produto_natural_id INT NOT NULL, -- ProductID 
    nome_produto VARCHAR(255),
    categoria VARCHAR(100),
    subcategoria VARCHAR(100),
    cor VARCHAR(50),
    tamanho VARCHAR(50),
    peso DECIMAL(10,2),
    classe_produto VARCHAR(50),
    estilo VARCHAR(50),
    UNIQUE (produto_natural_id)
);

CREATE TABLE dim_cliente (
    cliente_id_dim INT AUTO_INCREMENT PRIMARY KEY,
    cliente_natural_id INT NOT NULL,  -- CustumerID 
    conta VARCHAR(255),
    tipo_cliente VARCHAR(50), -- custumertype
    estado VARCHAR(100),
    pais VARCHAR(100),
    UNIQUE (cliente_natural_id)
);

CREATE TABLE fato_venda (
  fato_venda_id BIGINT AUTO_INCREMENT PRIMARY KEY,
  produto_id_dim INT,
  cliente_id_dim INT,
  territorio_id_dim INT,
  quantidade INT,
  preco_unitario DECIMAL(18,4),
  valor_total DECIMAL(18,4),
  tempo_inicial DATE,
  tempo_envio DATE,
  FOREIGN KEY (produto_id_dim) REFERENCES dim_produto(produto_id_dim),
  FOREIGN KEY (cliente_id_dim) REFERENCES dim_cliente(cliente_id_dim),
  FOREIGN KEY (territorio_id_dim) REFERENCES dim_territorio(territorio_id_dim)
);