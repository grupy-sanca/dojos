"""
## Enunciado
Você deve implementar a lógica de resolução de um ataque entre duas cartas de um jogo de TCG.
A função avaliará a carta atacante e a carta defensora, aplicando multiplicadores de vantagem
elemental para determinar a vencedora.

## Regras de Negócio
1. Existem quatro elementos possíveis: `Fogo`, `Água`, `Planta` e `Elétrico`.
2. **Vantagens Elementais:**
   - `Água` tem vantagem sobre `Fogo`.
   - `Fogo` tem vantagem sobre `Planta`.
   - `Planta` tem vantagem sobre `Água`.
   - `Elétrico` é neutro (não tem vantagem nem fraqueza contra nenhum elemento).
3. **Cálculo de Dano:** O dano base é o valor de `ataque` da carta atacante. Se o elemento da carta
atacante tiver vantagem sobre o elemento da carta defensora, o dano base é multiplicado por 2.
4. **Resolução:**
   - Se o Dano Calculado for **maior** que a `defesa` da carta defensora, retorna o nome da carta atacante.
   - Se o Dano Calculado for **menor** que a `defesa` da carta defensora, retorna o nome da carta defensora.
   - Se o Dano Calculado for **igual** à `defesa`, retorna a string `"Empate"`.

## Entrada
Dois dicionários: `atacante` e `defensor`. Cada dicionário possui as chaves:
    `"nome"` (string), `"ataque"` (int), `"defesa"` (int) e `"elemento"` (string).

## Saída
Uma string com o nome da carta vencedora ou `"Empate"`.

## Exemplos
- **Entrada:** `atacante={"nome": "Pika", "ataque": 30, "defesa": 10, "elemento": "Elétrico"}`,
`defensor={"nome": "Squirt", "ataque": 10, "defesa": 20, "elemento": "Água"}`
  - *Cálculo:* 30 (Dano) > 20 (Defesa).
  - **Saída:** `"Pika"`

- **Entrada:** `atacante={"nome": "Bulba", "ataque": 20, "defesa": 10, "elemento": "Planta"}`,
`defensor={"nome": "Squirt", "ataque": 10, "defesa": 30, "elemento": "Água"}`
  - *Cálculo:* Planta tem vantagem sobre Água. Dano = 20 * 2 = 40. 40 (Dano) > 30 (Defesa).
  - **Saída:** `"Bulba"`

>>> compara_ataque_defesa({"nome": "Bulba", "ataque": 200, "defesa": 10, "elemento": "Planta"}, {"nome": "Squirt", "ataque": 10, "defesa": 30, "elemento": "Água"})
'Bulba'

>>> compara_ataque_defesa({"nome": "Bulba", "ataque": 0, "defesa": 10, "elemento": "Planta"}, {"nome": "Squirt", "ataque": 10, "defesa": 30, "elemento": "Água"})
'Squirt'

>>> vantagem_atacante('Planta', 'Água')
True

>>> vantagem_atacante('Água', 'Planta')
False

>>> vantagem_atacante('Fogo', 'Água')
False

>>> vantagem_atacante('Água', 'Fogo')
True

>>> vantagem_atacante('Planta', 'Fogo')
False

>>> vantagem_atacante('Fogo', 'Planta')
True

>>> compara_ataque_defesa({"nome": "Bulba", "ataque": 20, "defesa": 10, "elemento": "Planta"}, {"nome": "Squirt", "ataque": 10, "defesa": 30, "elemento": "Água"})
'Bulba'

>>> compara_ataque_defesa({"nome": "Bulba", "ataque": 20, "defesa": 10, "elemento": "Elétrico"}, {"nome": "Squirt", "ataque": 10, "defesa": 30, "elemento": "Água"})
'Squirt'

>>> compara_ataque_defesa({"nome": "Bulba", "ataque": 20, "defesa": 10, "elemento": "Elétrico"}, {"nome": "Squirt", "ataque": 10, "defesa": 20, "elemento": "Elétrico"})
'Empate'

>>> compara_ataque_defesa({"nome": "Bulba", "ataque": 20, "defesa": 10, "elemento": "Planta"}, {"nome": "Squirt", "ataque": 10, "defesa": 40, "elemento": "Água"})
'Empate'

"""

def compara_ataque_defesa(atacante, defensor) -> str:
    ataque_atacante = atacante["ataque"] 
    defesa_defensor = defensor["defesa"]
    if vantagem_atacante(atacante["elemento"], defensor["elemento"]):
        ataque_atacante = 2 * ataque_atacante
    if ataque_atacante == defesa_defensor:
        return "Empate"
    if ataque_atacante > defesa_defensor:
      return atacante["nome"]
    return defensor["nome"]

def vantagem_atacante(elemento_atacante, elemento_defensor):
    if elemento_atacante == "Água" and elemento_defensor == "Fogo":
        return True
    if elemento_atacante == "Fogo" and elemento_defensor == "Planta":
        return True
    if elemento_atacante == "Planta" and elemento_defensor == "Água":
        return True
    return False
