
"""
https://www.codewars.com/kata/54b42f9314d9229fd6000d9c

Converta uma string para uma nova string onde cada caractere na nova string seja
"(" se esse caractere aparecer apenas uma vez na string original, ou ")" se
esse caractere aparecer mais de uma vez na string original. Ignore maiúsculas
e minúsculas ao determinar se um caractere é duplicado.

Exemplos

"din"      =>  "((("
"recede"   =>  "()()()"
"Success"  =>  ")())())"
"(( @"     =>  "))(("

>>> repete("din", "d")
False

>>> repete("ddin", "d")
True

>>> repete("recede", "e")
True

>>> montar_string("din")
'((('

>>> montar_string("ddin")
'))(('

>>> montar_string("Success")
')())())'

>>> montar_string("(( @")
'))(('
"""

def repete(string, letra):
    vezes = 0
    for c in string:
        if c.lower() == letra.lower():
            vezes += 1
        if vezes > 1:
            return True
    return False

def montar_string(palavra):
    resposta = ""
    for item in palavra:
        if repete(palavra, item):
            resposta += ')'
        else:
            resposta+= "("
    return resposta