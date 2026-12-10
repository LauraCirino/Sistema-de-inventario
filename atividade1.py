inventario = []

print("😁 Bem vindo ao Simulidador de Inventario")

while True:
    print("\n1 - adicionar item")
    print("2 - Remover item")
    print("3 - Mostra investario")
    print("4 - Sair")

    escolha = input("Escolha um opção ")

    if escolha == "1":
        item = input ("Digite o item para adicionar")
        inventario.append(item)
        print(f" 🔹 {item} adicionado ao inventario")
    elif escolha == "2":
        item = input("Digite o item para remover:")
        if item in inventario:
            inventario.remove(item)
            print(f"❌ {item} removido do inventario")
        else:
            print("⚠item não encontrado")
    elif escolha == "3":
        print("\n 📦 inventario atual")
        print(",".join(inventario) if inventario else "Vazio!")
    elif escolha == "4":
        print("🚀 saindo do sistema")
        break
    else:
        print("❌ Opção invalida! Tente novamente.")


    
        