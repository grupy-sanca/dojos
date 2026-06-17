"""
https://www.codewars.com/kata/52e864d1ffb6ac25db00017f

Construa uma função que, ao receber uma string contendo uma expressão em notação infixa,
retorne uma expressão idêntica em notação pós-fixa.

Os operadores usados serão +, -, *, / e ^, com associatividade à esquerda para todos
os operadores, exceto o ^.

A precedência dos operadores (da mais importante para a menos importante) é: 1) parênteses,
2) exponenciação, 3) multiplicação/divisão, 4) adição/subtração.

Os operandos serão inteiros de um dígito entre 0 e 9, inclusive.

Parênteses podem estar incluídos na entrada e têm garantia de estarem em pares corretos.

toPostfix("2+7*5"); // Should return "275*+"
toPostfix("3*3/(7+1)"); // Should return "33*71+/"
toPostfix("5+(6-2)*9+3^(7-1)"); // Should return "562-9*+371-^+"
toPostfix("1^2^3"); // Should return "123^^"
toPostfix("1+2"); // Should return "12+"


>>> traducao('1+2','+')
'12+'
>>> traducao('1+1', '+')
'11+'
>>> traducao('1+1+1','+')
'111++'
>>> traducao('1-1-1','-')
'111--'

>>> separa_soma("2+7*5")
['2+7']

>>> separa_soma("2+7+7")
['2+7+7']

>>> separa_soma("2+7+7-1")
['2+7+7']

>>> operadores_a_direita("2+7+7-1*2^3/4)
2771234^  ++-*^
"""
operacoes_em_prioridade = {
    "+":0, 
    "-":0, 
    "*":1, 
    "/":1, 
    "^":2
}

def traducao(conta, operacao):
    conta_mais = conta.count(operacao)
    replaced = conta.replace(operacao,'')
    return replaced+conta_mais*operacao

def separa_soma(conta):
    operacoes = ["+", "-", "*", "/", "^"]
    ultimo_indice_soma = -1
    retorno = []
    soma = ""
    resto = "" 
    for i, digito in enumerate(conta):
        if digito == "+":
            ultimo_indice_soma = i
    soma = conta[:ultimo_indice_soma + 2]
    return [soma]
          