print("pesquisa de satisfação - TudoWeb")

excelente = 0
ruim = 0

for i in range(59):
    print(f"\nEntrevistado {i+1}")

    nome = input("Nome:")
    idade = int(input("Idade:"))

    print("Opinião:")
    print("1 - EXCELENTE")
    print("2 - BOM")
    print("3 - RUIM")

    opiniao = int(input("Digite sua opinião: "))

    if opiniao == 1:
        excelente += 1
    elif opiniao == 3:
        ruim += 1

print("\nRESULTADO FINAL")
print(f"Quantidade de EXCELENTE: {excelente}")
print(f"Quantidade de RUIM: {ruim}")

