# -*- coding: utf-8 -*-
"""Fase 09 - Repetição Condicional (while)."""
import ast


def _tem_while(arvore):
    return any(isinstance(no, ast.While) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_while(arvore):
        return "Usa o laço while para repetir enquanto carga < 100."
    if env.get("carga") != 100:
        return "A variável carga deve chegar exatamente a 100."
    if saida.strip() != "100":
        return "Exibe o valor final de carga fora do while: print(carga)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_while(arvore):
        return "Usa while contagem > 0: para fazer a contagem regressiva."
    linhas = [x.strip() for x in saida.splitlines() if x.strip()]
    if linhas != ["3", "2", "1", "DECOLAR"]:
        return "A saída deve mostrar 3, 2, 1 e por último DECOLAR."
    return None


FASE = {
    "numero": 9,
    "titulo": "Fluxo Contínuo",
    "boas_vindas_aria": "Quando não sabemos quantas voltas faltam, usamos while (enquanto) até atingir a meta.",
    "missoes": [
        {
            "titulo": "Recarga até o Topo",
            "objetivo": "Com carga = 40, usa while carga < 100: somando carga += 20 a cada volta, e exibe carga no final.",
            "secoes": [
                {
                    "titulo": "O laço while (enquanto)",
                    "paragrafos": [
                        "while significa 'enquanto'. O bloco repete enquanto a condição for verdadeira.",
                        "É fundamental alterar a variável dentro do laço para a condição parar em algum momento.",
                    ],
                    "exemplo": "x = 0\nwhile x < 30:\n    x += 10\nprint(x)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "carga": 40},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 55,
            "sucesso": "Capacitor carregado a 100%! Energia atual: {energia}.",
            "dicas": [
                "Escreve while carga < 100: com dois-pontos.",
                "Dentro do while (4 espaços), atualiza com carga += 20.",
                "Fora do while (sem espaços), chama print(carga).",
            ],
        },
        {
            "titulo": "Contagem Regressiva",
            "objetivo": 'Com contagem = 3, usa while contagem > 0: para exibir contagem e diminuir contagem -= 1; no final exibe "DECOLAR".',
            "secoes": [
                {
                    "titulo": "Passo a passo da contagem",
                    "paragrafos": [
                        "Exibe o número antes de diminuir 1 para que o 3 apareça primeiro.",
                        "Quando contagem chegar a 0, o while termina e a linha seguinte é executada.",
                    ],
                    "exemplo": 'n = 2\nwhile n > 0:\n    print(n)\n    n -= 1\nprint("FIM")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "contagem": 3},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 55,
            "sucesso": "Lançamento orbital concluído! Energia atual: {energia}.",
            "dicas": [
                "Dentro do while: primeiro print(contagem), depois contagem -= 1.",
                'Fora do while (sem recuo): print("DECOLAR").',
                "Verifica se contagem -= 1 está dentro do bloco recuado.",
            ],
        },
    ],
}