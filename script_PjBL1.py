import time

# GUARDA AS VARIAVEIS PRA USAR NO RESUMO
imc = 0.0
meta_agua = 0.0
calorias_gastas = 0.0
minutos_exercicio_hoje = 0.0
classificacao_imc = "Não calculado"
peso = 0.0 

while True:
    print("\n----MENU----")
    print("Opção 1 - Calcular IMC")
    print("Opção 2 - Calcular meta diária de hidratação")
    print("Opção 3 - Estimar gasto calórico de atividade física")
    print("Opção 4 - Verificar meta diária de exercício (tempo)")
    print("Opção 5 - Apresentar resumo diário")
    print("Opção 6 - Sair")

    opcao_escolhida = input("Escolha uma opção: ")

    if opcao_escolhida == "6":  # OPÇÃO 6 - SAIR
        print("Fechando menu...")
        time.sleep(1)
        break

    elif opcao_escolhida == "1":  # OPÇÃO 1 - IMC
        if peso == 0.0:
            peso = float(input("Digite seu peso (kg): "))
        else:
            print(f"Usando peso já informado: {peso} kg")
            
        altura = float(input("Digite sua altura (em metros): "))
        imc = peso / (altura**2)  # CALCULO IMC
        imc = round(imc, 2)  # ARREDONDA COM 2 CASAS DECIMAIS
        
        if imc >= 30:  # CLASSFICACAO IMC
            classificacao_imc = "Obesidade, é recomendado que consulte um nutricionista."
        elif imc >= 25:
            classificacao_imc = "Sobrepeso, cuidado com a alimentação!"
        elif imc >= 18.5:
            classificacao_imc = "Peso Normal!"
        else:
            classificacao_imc = "Baixo Peso, é recomendado que consulte um nutricionista."
            
        print(f"Seu IMC é: {imc}, você está na classificação: {classificacao_imc}")
        time.sleep(3)

    elif opcao_escolhida == "2":  # OPÇÃO 2 - META HIDRATACAO
        if peso == 0.0:
            peso = float(input("Digite seu peso (kg): "))
        else:
            print(f"Usando peso já informado: {peso} kg")
            
        meta_agua = (peso * 35) / 1000
        meta_agua = round(meta_agua, 2)
        print(f"Sua meta diária de hidratação é: {meta_agua} L")
        time.sleep(3)

    elif opcao_escolhida == "3":  # OPÇÃO 3 - GASTO CALORICO
        if peso == 0.0:
            peso = float(input("Digite seu peso (kg): "))
        else:
            print(f"Usando peso já informado: {peso} kg")
            
        minutos = float(input("Digite por quanto tempo durou seu exercício (em minutos): "))
        print("1. Corrida") 
        print("2. Caminhada") 
        exercicio = input("Escolha qual exercicio você fez: ")
        
        if exercicio == "1":
            calorias_gastas = 8.0 * peso * (minutos / 60)
            calorias_gastas = round(calorias_gastas, 2)
            print(f"Seu gasto calórico foi de: {calorias_gastas} kcal")
        elif exercicio == "2":
            calorias_gastas = 3.0 * peso * (minutos / 60)
            calorias_gastas = round(calorias_gastas, 2)
            print(f"Seu gasto calórico foi de: {calorias_gastas} kcal")
        else:
            print("Exercício inválido!")
        time.sleep(3)

    elif opcao_escolhida == "4":  # OPÇÃO - META DIARIA EXERCICIO
        minutos_exercicio_hoje = float(input("Digite quanto tempo de exercício fez hoje (em minutos): "))
        if minutos_exercicio_hoje >= 30:
            print("Boa! Você já bateu a meta de exercício diário.")
        else:
            minutos_faltantes = 30 - minutos_exercicio_hoje
            print(f"Quase lá... Você ainda precisa de: {minutos_faltantes} minutos de exercício para bater a meta de hoje. Bora?")
        time.sleep(3)

    elif opcao_escolhida == "5":  # OPÇÃO 5 - RESUMO DIARIO
        print(f"\nSegue resumo dos seus treinos e metas fitness:")
        print(f"IMC = {imc}, classificação: {classificacao_imc}")
        print(f"Meta diária de água = {meta_agua} L")
        print(f"Calorias gastas = {calorias_gastas} kcal")
        print(f"Minutos de exercício feitos hoje = {minutos_exercicio_hoje}")
        time.sleep(5) 

    else:
        print("Opção inválida, tente novamente!")
        time.sleep(3)