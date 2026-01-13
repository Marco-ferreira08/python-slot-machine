import random, os, time

# ---------- CONFIGURAÇÕES ----------
EMOJIS = ['🍒', ' ', '🔔', '⭐', '💎', '7️⃣', ' ']

PAYTABLE = {
    ('7️⃣', '7️⃣', '7️⃣'): 100,
    ('💎', '💎', '💎'): 50,
    ('⭐', '⭐', '⭐'): 30,
    ('🔔', '🔔', '🔔'): 20,
    ('🍋', ' ', ' '): 10,
    ('🍒', ' ', ' '): 5,
    ('🍀', ' ', ' '): 3
}
WILDCARD = ' '  # curinga: conta como qualquer símbolo para 2 iguais
LINES = 3        # linhas de pagamento (horizontal, diagonal cima, diagonal baixo)
SALDO_INICIAL = 1000
APOSTA_MIN = 10
APOSTA_MAX = 100000
CLEAR = lambda: os.system('cls' if os.name=='nt' else 'clear')

# ---------- LÓGICA ----------
def giro():
    return [random.choice(EMOJIS) for _ in range(9)]  # 3x3 grade

def mostrar_grade(g):
    print("\n" + "-"*23)
    for i in range(0, 9, 3):
        print(" | ".join(g[i:i+3]))
    print("-"*23 + "\n")

def linhas_pag(g):
    return [
        [g[0], g[1], g[2]],  # topo
        [g[3], g[4], g[5]],  # meio
        [g[6], g[7], g[8]],  # base
        [g[0], g[4], g[8]],  # diagonal principal
        [g[2], g[4], g[6]]   # diagonal secundária
    ]

def premiacao(aposta, linhas):
    total = 0
    for lin in linhas:
        # 3 iguais
        if lin[0] == lin[1] == lin[2]:
            total += aposta * PAYTABLE.get(tuple(lin), 0)
        # 2 iguais + curinga
        elif (lin[0] == lin[1] and lin[2] == WILDCARD) or \
             (lin[0] == lin[2] and lin[1] == WILDCARD) or \
             (lin[1] == lin[2] and lin[0] == WILDCARD):
            par = [x for x in lin if x != WILDCARD][0]
            total += aposta * (PAYTABLE.get((par, par, par), 0) // 4)
    return total

# ---------- LOOP ----------
def main():
    saldo = SALDO_INICIAL
    CLEAR()
    print("🎰 BEM-VINDO AO CAÇA-NÍQUEL DO SKYNET  ")
    while True:
        print(f"Saldo: R${saldo}")
        aposta = input(f"Aposta (R${APOSTA_MIN}-{APOSTA_MAX}) ou [Enter] para sair: ").strip()
        if not aposta:
            print("Volte sempre!")
            break
        try:
            aposta = int(aposta)
            if not (APOSTA_MIN <= aposta <= min(APOSTA_MAX, saldo)):
                raise ValueError
        except ValueError:
            print("Aposta inválida.")
            continue
        saldo -= aposta
        g = giro()
        mostrar_grade(g)
        ganho = premiacao(aposta, linhas_pag(g))
        if ganho:
            print(f"💰 VOCÊ GANHOU R${ganho}!")
            saldo += ganho
        else:
            print("😵 Sem prêmio desta vez.")
        if saldo < APOSTA_MIN:
            print("Saldo insuficiente. Game over.")
            break
        time.sleep(1.5)
        CLEAR()

if __name__ == "__main__":
    main()