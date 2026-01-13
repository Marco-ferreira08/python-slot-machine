# 🎰 Caça-Níquel em Python (Terminal)

Um **jogo de caça-níquel em Python**, executado diretamente no terminal, que simula uma máquina clássica 3x3 com linhas horizontais e diagonais, sistema de apostas, tabela de prêmios e símbolo curinga.

Simples, direto e honesto — como os bons programas sempre foram.

---

## 📌 Funcionalidades

- 🎲 Grade **3x3** com símbolos aleatórios  
- 📏 **5 linhas de pagamento**:
  - 3 horizontais  
  - 2 diagonais  
- 💰 Sistema de apostas com saldo inicial  
- 📊 Tabela de prêmios (*paytable*) configurável  
- 🃏 Símbolo **curinga** que completa pares  
- 🖥️ Interface limpa no terminal  
- 🪟 Compatível com Windows, Linux e macOS  

---

## 🎮 Como o jogo funciona

1. O jogador começa com um **saldo inicial**
2. Define o valor da aposta dentro dos limites permitidos
3. A máquina gira e exibe a grade 3x3
4. O jogo verifica as linhas vencedoras:
   - **3 símbolos iguais** → prêmio máximo  
   - **2 símbolos iguais + curinga** → prêmio reduzido  
5. O saldo é atualizado
6. O jogo termina quando:
   - O jogador decide sair  
   - O saldo fica abaixo da aposta mínima  

---

## 💰 Tabela de Prêmios

| Combinação | Multiplicador |
|----------|---------------|
| 7️⃣ 7️⃣ 7️⃣ | x100 |
| 💎 💎 💎 | x50 |
| ⭐ ⭐ ⭐ | x30 |
| 🔔 🔔 🔔 | x20 |
| 🍋 ␣ ␣ | x10 |
| 🍒 ␣ ␣ | x5 |
| 🍀 ␣ ␣ | x3 |

🔸 O símbolo **␣ (espaço)** funciona como **curinga** para combinações de dois símbolos iguais.

📚 Objetivo do Projeto:
Este projeto tem fins educacionais, sendo ideal para praticar:
- Lógica de programação
- Uso de listas e dicionários
- Funções e controle de fluxo
- Simulação de regras e estados
- Interface simples em terminal

---

## ⚙️ Configurações

As principais configurações do jogo ficam no início do código:

```python
SALDO_INICIAL = 1000
APOSTA_MIN = 10
APOSTA_MAX = 100000
EMOJIS = ['🍒', ' ', '🔔', '⭐', '💎', '7️⃣', ' ']

🧠 Estrutura do Código:

giro() → Gera a grade 3x3
mostrar_grade() → Exibe a grade no terminal
linhas_pag() → Define as linhas de pagamento
premiacao() → Calcula os ganhos
main() → Loop principal do jogo
