# //////////////////////// 1009

# --

nome_vendedor = str(input(""))
sal_fixo_vendedor = float(input())
vendas_mes_vendedor = float(input())

sal_total_vendedor = (sal_fixo_vendedor + (vendas_mes_vendedor * 0.15))

print(f"TOTAL = R$ {sal_total_vendedor:.2f}")