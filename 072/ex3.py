"""
## Enunciado
Você precisa criar o processador de status de um mascote virtual de monitoramento.
Ele recebe o status atual de "saúde" do mascote e uma fila de eventos, e deve retornar
o estado final após processar todos os eventos em ordem.

## Regras de Negócio
1. O atributo `saúde` é um número inteiro cujo limite máximo é `100` e o mínimo é `0`.
2. Existem três tipos de eventos possíveis na fila:
   - `"tick"`: Ocorre a passagem do tempo. Reduz a `saúde` em `5` pontos.
   - `"erro"`: Ocorreu uma falha. Reduz a `saúde` em `25` pontos.
   - `"manutencao"`: Ação do usuário. Aumenta a `saúde` em `30` pontos.
3. **Travas:** Se um decréscimo fizer a saúde ficar negativa, ela deve ser travada em `0`.
Se um acréscimo fizer passar de `100`, ela deve ser travada em `100`.
4. **Alerta:** Se, a qualquer momento *durante* a iteração da fila de eventos, a `saúde`
atingir um valor menor ou igual a `20`, o sistema entra em colapso.
O campo `"alerta"` do retorno deve ser marcado como `True` e permanecer `True`,
mesmo que uma `"manutencao"` posterior recupere a saúde acima de 20.

## Entrada
- `saude_inicial` (int): Um número entre 0 e 100.
- `eventos` (lista de strings): Uma lista contendo os eventos, por exemplo, `["tick", "erro", "manutencao"]`.

## Saída
Um dicionário com o formato: `{"saude": int, "alerta": bool}`

## Exemplos
- **Entrada:** `saude_inicial=100`, `eventos=["tick", "tick", "manutencao"]`
  - *Processamento:* 100 -> 95 -> 90 -> 100 (teto). Alerta não ativado.
  - **Saída:** `{"saude": 100, "alerta": False}`

- **Entrada:** `saude_inicial=40`, `eventos=["erro", "manutencao"]`
  - *Processamento:* 40 -> 15 (Alerta ativado!) -> 45.
  - **Saída:** `{"saude": 45, "alerta": True}`

>>> calcula_saude(100, [])
{'saude': 100, 'alerta': False}

>>> calcula_saude(100, ['tick'])
{'saude': 95, 'alerta': False}


>>> calcula_saude(100, ['tick', 'tick', 'tick', 'tick'])
{'saude': 80, 'alerta': False}


>>> calcula_saude(100, ['tick', 'tick', 'tick', 'tick', 'manutencao'])
{'saude': 100, 'alerta': False}

>>> calcula_saude(10, ['tick', 'tick', 'tick'])
{'saude': 0, 'alerta': True}

>>> calcula_saude(100, ['tick', 'tick', 'tick', 'tick', 'manutencao', 'erro'])
{'saude': 75, 'alerta': False}

>>> calcula_saude(100, ['tick', 'tick', 'manutencao'])
{'saude': 100, 'alerta': False}

>>> calcula_saude(40, ['erro', 'manutencao'])
{'saude': 45, 'alerta': True}
"""

def calcula_saude(saude_inicial, eventos):
    saude = saude_inicial
    teve_alerta = False
    for evento in eventos:
        if evento == 'tick':
            saude -= 5
        if evento == 'manutencao':
            saude += 30
        if evento == 'erro':
            saude -= 25
        if saude <= 20:
            teve_alerta = True
        saude = max(0,min(saude, 100))
    return {'saude': saude, 'alerta': teve_alerta}