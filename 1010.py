# //////////////////////// 1010

cod_01, quant_01, valor_01 = input().split()
cod_02, quant_02, valor_02 = input().split()

quant_01 = int(quant_01)
quant_02 = int(quant_02)
valor_01 = float(valor_01)
valor_02 = float(valor_02)

valor_total = (quant_01 * valor_01) + (quant_02 * valor_02)
print(f"VALOR A PAGAR: R$ {valor_total:.2f}")