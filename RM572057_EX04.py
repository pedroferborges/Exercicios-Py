print("1.CDB / 2.LCI / 3.LCA")
tipo = int(input("Tipo: "))
if tipo not in [1, 2, 3]:
    print("Inválido!")
else:
    valor = float(input("Valor: "))
    dias = int(input("Dias: "))
    if tipo == 1:
        aliq = 0.225 if dias <= 180 else (0.20 if dias <= 360 else (0.175 if dias <= 720 else 0.15))
        print(f"Imposto de Renda: R$ {valor * aliq:.2f}")
    else:
        print("Isento de IR.")
input("\nProcesso finalizado. Pressione Enter para sair...")