# 🍎 Health & Fitness Tracker (Python BSI)

Este é um script interativo em Python desenvolvido para auxiliar no monitoramento de métricas de saúde e metas de bem-estar diárias. O projeto foi criado como parte das atividades de **Sistemas de Informação (BSI)**.

## 🚀 Funcionalidades

O programa oferece um menu interativo com as seguintes opções:

1.  **Cálculo de IMC:** Calcula o Índice de Massa Corporal e fornece a classificação (Baixo Peso, Peso Normal, Sobrepeso ou Obesidade).
2.  **Meta de Hidratação:** Calcula a quantidade ideal de água diária com base no peso corporal.
3.  **Gasto Calórico:** Estima as calorias queimadas em atividades de Corrida ou Caminhada.
4.  **Meta de Exercício:** Verifica se você atingiu a meta recomendada de 30 minutos de atividade física.
5.  **Resumo Diário:** Apresenta um relatório consolidado com todas as métricas da sessão.

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **Biblioteca `time`** (para melhor experiência de navegação no terminal)

## 🧠 Lógica de Cálculo Utilizada

O sistema utiliza as seguintes fórmulas para o processamento dos dados:

* **Índice de Massa Corporal (IMC):**
  $$IMC = \frac{peso}{altura^2}$$

* **Meta de Hidratação Diária:**
  $$Meta (L) = \frac{peso \times 35}{1000}$$

* **Estimativa de Gasto Calórico:**
  * **Corrida:** $8.0 \times peso \times \left(\frac{minutos}{60}\right)$
  * **Caminhada:** $3.0 \times peso \times \left(\frac{minutos}{60}\right)$

## 📋 Como Executar

1. Tenha o Python instalado no seu computador.
2. Baixe o arquivo `script_PjBL1.py`.
3. No terminal, execute:
   ```bash
   python script_PjBL1.py
