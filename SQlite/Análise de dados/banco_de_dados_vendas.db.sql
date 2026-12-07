SELECT * from fornecedores;

SELECT * from marcas;

SELECT COUNT(*) AS Qtd_Categorias from categorias;

SELECT COUNT(*) AS Qtd_Clientes from clientes;

SELECT COUNT(*) AS Qtd_Fornecedores from fornecedores;

SELECT COUNT(*) AS Qtd_ItensVenda from itens_venda;

SELECT * FROM vendas LIMIT 10;

SELECT COUNT(*) AS Qtd_Vendas FROM vendas;

SELECT DISTINCT(strftime('%Y',data_venda)) As Ano FROM vendas ORDER BY Ano;

SELECT strftime('%Y',data_venda) As Ano, COUNT(id_venda)  AS Total_Vendas 
FROM vendas
GROUP BY Ano
ORDER BY Ano;

SELECT strftime('%Y',data_venda) As Ano, strftime('%m', data_venda) As Mes, COUNT(id_venda)  AS Total_Vendas 
FROM vendas
GROUP BY Ano, Mes
ORDER BY Ano;

SELECT strftime('%Y',data_venda) As Ano, 
strftime('%m', data_venda) As Mes, 
strftime('%d', data_venda) As Dia,
COUNT(id_venda)  AS Total_Vendas 
FROM vendas
GROUP BY Ano, Mes, Dia
ORDER BY Ano;

SELECT strftime('%Y',data_venda) As Ano, strftime('%m', data_venda) As Mes, COUNT(id_venda)  AS Total_Vendas
FROM vendas
WHERE strftime('%m', data_venda) = '07' and strftime('%Y', data_venda) = '2021';

SELECT *, strftime('%d-%m-%Y %H:%M', data_venda) As data_completa from vendas;

SELECT strftime('%Y', data_venda) AS Ano, strftime('%m', data_venda) AS Mes, COUNT(id_venda) AS Total_Vendas
FROM vendas
WHERE Mes = '01' OR Mes = '11' OR Mes = '12'
GROUP BY Ano, Mes
ORDER BY Ano;