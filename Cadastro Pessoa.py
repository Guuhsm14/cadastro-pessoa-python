def main():
    nome = input("Digite o nome: ").strip()

    while True:
        try:
            idade = int(input("Digite a idade: "))
            if idade < 0:
                print("A idade não pode ser negativa.")
                continue
            break
        except ValueError:
            print("Digite um número inteiro válido para a idade.")

    while True:
        try:
            salario_texto = input("Digite o salário (ex.: 2500.00): ").replace(",", ".")
            salario = float(salario_texto)
            if salario < 0:
                print("O salário não pode ser negativo.")
                continue
            break
        except ValueError:
            print("Digite um valor numérico válido para o salário.")

    print("\n--- Dados cadastrados ---")
    print(f"Nome: {nome}")
    print(f"Idade: {idade} anos")
    print(f"Salário: R$ {salario:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))


if __name__ == "__main__":
    main()
