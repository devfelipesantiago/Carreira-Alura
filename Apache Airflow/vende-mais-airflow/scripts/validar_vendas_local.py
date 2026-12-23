"""Validação local das funções de helpers/vendas.py, sem subir o Airflow.

Casos executados:
1. CSV válido (data/vendas_2026-05-23.csv) -> extrair + transformar + carregar
2. CSV sem coluna obrigatória (valor_unitario removida) -> ValueError esperado
3. CSV só com cabeçalho (data/vendas_2026-05-22.csv) -> ValueError esperado
4. Arquivo inexistente -> FileNotFoundError esperado

Uso (a partir da raiz do projeto vende-mais-airflow, com pandas instalado):
    python scripts/validar_vendas_local.py
"""
import sys
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE))
from helpers.vendas import carregar_resumo, extrair_vendas, transformar_vendas

OUT = BASE / "data" / "output" / "validacao_local"
OUT.mkdir(parents=True, exist_ok=True)

print("=== Caso 1: CSV válido ===")
valido = BASE / "data" / "vendas_2026-05-23.csv"
resultado = extrair_vendas(str(valido))
print(f"extrair_vendas -> linhas={resultado['linhas']}")
intermediario = OUT / "resumo_categoria_2026-05-23.csv"
transformar_vendas(str(valido), str(intermediario))
final = OUT / "final" / "resumo_categoria_2026-05-23.csv"
carregar_resumo(str(intermediario), str(final))
print("resumo final:")
print(final.read_text(encoding="utf-8").strip())

print("\n=== Caso 2: CSV sem coluna obrigatória ===")
df = pd.read_csv(valido).drop(columns=["valor_unitario"])
sem_coluna = OUT / "vendas_sem_valor_unitario.csv"
df.to_csv(sem_coluna, index=False)
try:
    extrair_vendas(str(sem_coluna))
    print("FALHOU: nenhuma exceção levantada")
except ValueError as e:
    print(f"ValueError (esperado): {e}")

print("\n=== Caso 3: CSV só com cabeçalho ===")
try:
    extrair_vendas(str(BASE / "data" / "vendas_2026-05-22.csv"))
    print("FALHOU: nenhuma exceção levantada")
except ValueError as e:
    print(f"ValueError (esperado): {e}")

print("\n=== Caso 4: arquivo inexistente ===")
try:
    extrair_vendas(str(BASE / "data" / "vendas_2099-01-01.csv"))
    print("FALHOU: nenhuma exceção levantada")
except FileNotFoundError as e:
    print(f"FileNotFoundError (esperado): {e}")
