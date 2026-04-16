preco = float(input("Digite o preço do carro: "))
print(f"Preço à vista (20% desc): R$ {preco * 0.8:.2f}")

for parc in range(6, 66, 6):
    acrescimo = (parc / 6) * 0.03
    final = preco * (1 + acrescimo)
    print(f"{parc}x de R$ {final/parc:.2f} | Total: R$ {final:.2f}")
input("\nProcesso finalizado. Pressione Enter para sair...")