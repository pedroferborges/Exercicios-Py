divida = float(input("Digite o valor da divida: "))
print(f"{'Total':<10} {'Juros':<10} {'Parc':<5} {'Vlr Parc':<10}")

for p in [1, 3, 6, 9, 12]:
    jr_pct = 0 if p == 1 else (0.10 if p == 3 else (0.15 if p == 6 else (0.20 if p == 9 else 0.25)))
    v_juros = divida * jr_pct
    total = divida + v_juros
    print(f"R$ {total:<8.2f} R$ {v_juros:<8.2f} {p:<5} R$ {total/p:<8.2f}")
input("\nProcesso finalizado. Pressione Enter para sair...")