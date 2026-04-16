print("--- SISTEMA DE VOTAÇÃO BIDU ---")
qtd = int(input("Informe o número de colaboradores: "))
votos = {"segunda-feira": 0, "terça-feira": 0, "quarta-feira": 0, "quinta-feira": 0, "sexta-feira": 0}

for i in range(qtd):
    v = input(f"Voto {i+1} (segunda-feira a sexta-feira): ").lower().strip()
    if v in votos:
        votos[v] += 1
    else:
        print("Dia inválido!")

vencedor = max(votos, key=votos.get)
print(f"O dia escolhido pelos colaboradores é: {vencedor}")
input("\nProcesso finalizado. Pressione Enter para sair...")