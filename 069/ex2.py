"""
Complete a solução para que ela remova todo o texto que segue qualquer um
dos marcadores de comentário passados. Qualquer espaço em branco no final
da linha também deve ser removido.

Exemplo

apples, pears # and bananas
grapes
bananas # apples

Saída:

apples, pears
grapes
bananas

>>> remove_espaco_no_final('grapes')
'grapes'

>>> remove_espaco_no_final('grapes ')
'grapes'

>>> remove_espaco_no_final('grapes grapes')
'grapes grapes'

>>> remove_espaco_no_final(' ')
''

>>> remove_espaco_no_final('grapes   ')
'grapes'

>>> remove_comentario("bananas # apples")
'bananas '

>>> remove_comentario("bananas # # apples")
'bananas '

>>> remove_comentario("bananas ")
'bananas '

>>> remove_comentario("bananas #")
'bananas '

>>> remove_comentario("#")
''

>>> quebra_linha('apples, pears # and bananas\\ngrapes\\nbananas # apples')
['apples, pears # and bananas', 'grapes', 'bananas # apples']

>>> quebra_linha('apples, pears # and bananas')
['apples, pears # and bananas']

>>> quebra_linha('\\napples, pears # and bananas\\ngrapes\\nbananas # apples')
['', 'apples, pears # and bananas', 'grapes', 'bananas # apples']

>>> limpa_texto('apples, pears # and bananas\\ngrapes\\nbananas # apples')
'apples, pears\\ngrapes\\nbananas'

>>> limpa_texto('apples, pears # and bananas')
'apples, pears'

>>> limpa_texto('\\napples, pears')
'apples, pears'
"""

def remove_espaco_no_final(texto):
    tamanho = len(texto)
    for i, letra in enumerate(texto[::-1]):
        if letra != " ":
            return texto[:tamanho-i]
    return ""

def remove_comentario(texto):
    retorno = texto.split('#')[0]
    return retorno


def quebra_linha(texto):
    return texto.split("\n")

def limpa_texto(texto):
    return '\n'.join(
        [remove_espaco_no_final(remove_comentario(linha)) 
        for linha in quebra_linha(texto) if linha != ""]
    )