"""
## Enunciado
Sistemas de assinatura precisam cobrar o valor proporcional (pro-rata) quando um usuário faz o
upgrade de um plano no meio do ciclo de faturamento. Sua função deve calcular o valor exato dessa
fatura mista.

## Regras de Negócio
1. O sistema cobra o plano antecipadamente. O cálculo deve descobrir quanto custou os dias usados
no plano antigo, somar com os dias que serão usados no plano novo até o fim do ciclo, e retornar
o valor total a ser pago na fatura daquele mês.
2. A contagem de dias usados no plano antigo exclui o dia do upgrade. Ex: Upgrade no dia 10,
significa que usou 9 dias do plano antigo.
3. A contagem de dias do plano novo inclui o dia do upgrade. Ex: Num mês de 30 dias, upgrade
no dia 10, significa que usará 21 dias do plano novo.
4. O valor diário de um plano é a divisão simples do valor mensal pelo total de dias do mês.
O arredondamento só deve ser feito no final da soma.
5. O valor final deve ser arredondado para duas casas decimais (use a função embutida `round(valor, 2)`).

## Entrada
- `valor_antigo` (float): Valor mensal do plano anterior.
- `valor_novo` (float): Valor mensal do novo plano.
- `dia_upgrade` (int): O dia do mês em que a mudança ocorreu.
- `dias_no_mes` (int): O total de dias daquele mês (ex: 28, 30, 31).

## Saída
Um float contendo o valor final da fatura.

## Exemplos
- **Entrada:** `valor_antigo=30.00`, `valor_novo=60.00`, `dia_upgrade=16`, `dias_no_mes=30`
  - *Cálculo:* 15 dias usando o de 30 (R$ 15,00) + 15 dias usando o de 60 (R$ 30,00).
  - **Saída:** `45.00`

- **Entrada:** `valor_antigo=100.00`, `valor_novo=200.00`, `dia_upgrade=1`, `dias_no_mes=31`
  - *Cálculo:* 0 dias no antigo + 31 dias no novo.
  - **Saída:** `200.00`

>>> calcula_total(100.00, 200.00, 1,31)
'200.00'


>>> calcula_total(0.00, 200.00, 31 ,31)
'6.45'

>>> calcula_total(100.00, 200.00, 2, 31)
'196.77'

>>> calcula_total(30.00, 60.00, 16, 30)
'45.00'
"""

def calcula_total(valor_antigo, valor_novo, dia_upgrade, dias_no_mes) -> str:
    preco_dia_antigo = valor_antigo/dias_no_mes
    preco_dia_novo = valor_novo/dias_no_mes
    soma_passado = preco_dia_antigo*(dia_upgrade-1)
    soma_novo = preco_dia_novo*(dias_no_mes-dia_upgrade+1)
    return f"{round(soma_novo + soma_passado, 2):.2f}"