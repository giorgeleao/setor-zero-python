# -*- coding: utf-8 -*-
"""Fase 02: A Reserva Oculta — variáveis e armazenamento de valores."""
import ast


def _ini_2_1(ctx):
    return {"energia_base": ctx["energia"]}


def _ver_2_1(arvore, saida, env, ini):
    tem_assign = any(
        isinstance(no, ast.Assign)
        and len(no.targets) == 1
        and isinstance(no.targets[0], ast.Name)
        and no.targets[0].id == "carga"
        for no in ast.walk(arvore)
    )
    if not tem_assign:
        return "Crie a variável carga atribuindo um número (ex.: carga = 40)."
    if "carga" not in env or not isinstance(env["carga"], (int, float)) or isinstance(env["carga"], bool):
        return "A variável carga precisa guardar um valor numérico."
    if env["carga"] <= 0:
        return "Escolha um valor maior que zero para carga."
    if not saida.strip():
        return "Mostre o valor guardado usando print(carga)."
    return None


def _eng_2_1(env, ini, saida):
    return ini["energia_base"] + int(env["carga"])


def _ini_2_2(ctx):
    return {"energia_base": ctx["energia"]}


def _ver_2_2(arvore, saida, env, ini):
    atribuicoes = [
        no for no in ast.walk(arvore)
        if isinstance(no, ast.Assign)
        and len(no.targets) == 1
        and isinstance(no.targets[0], ast.Name)
        and no.targets[0].id == "carga"
    ]
    if len(atribuicoes) < 2:
        return "Atribua um valor inicial a carga e depois atualize carga com um novo número."
    if "carga" not in env or not isinstance(env["carga"], (int, float)) or isinstance(env["carga"], bool) or env["carga"] <= 0:
        return "Deixe carga com um número positivo após a atualização."
    if not saida.strip():
        return "Exiba o valor atualizado com print(carga)."
    return None


def _eng_2_2(env, ini, saida):
    return ini["energia_base"] + int(env["carga"])


FASE = {
    "numero": 2,
    "titulo": "A Reserva Oculta",
    "boas_vindas_aria": "Sob a praça central há um banco de baterias intacto. Sem anotar o valor na memória, o sistema não sabe quanta força existe ali.",
    "missoes": [
        {
            "titulo": "Guardar a Primeira Leitura",
            "objetivo": "Crie a variável carga com um número positivo e exiba com print(carga).",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A ARIA detectou um reservatório subterrâneo de energia, mas o painel físico está apagado.",
                        "Para aproveitar essa reserva, precisamos guardar o valor na memória do programa.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Uma variável funciona como uma caixinha com etiqueta onde guardamos um dado.",
                        "O sinal = não significa 'igual de matemática' aqui: ele coloca o valor da direita dentro do nome da esquerda.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Veja como guardar a quantidade de figurinhas de um álbum e mostrar na tela:",
                    ],
                    "exemplo": "figurinhas = 15\nprint(figurinhas)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Crie a variável carga com um número positivo (sem aspas) e exiba o valor com print(carga).",
                    ],
                },
            ],
            "inicial": _ini_2_1,
            "verificar": _ver_2_1,
            "energia_final": _eng_2_1,
            "sucesso": "Leitura registrada na memória do setor! Energia: {energia}.",
            "dicas": [
                "Escreva carga = seguido de um número maior que zero.",
                "Números não precisam de aspas quando vamos usar como valor.",
                "Use print(carga) para mostrar o conteúdo da variável.",
            ],
        },
        {
            "titulo": "Atualizar a Leitura",
            "objetivo": "Defina carga, mude o valor de carga em uma nova linha e mostre com print(carga).",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A primeira leitura foi só um teste rápido. Ao calibrar os terminais, o valor disponível mudou e precisa ser atualizado.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Uma variável pode receber um novo valor depois de criada: o valor antigo é substituído pelo novo.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Acompanhe como o saldo de moedas muda quando você ganha mais:",
                    ],
                    "exemplo": "moedas = 10\nmoedas = 25\nprint(moedas)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Atribua um valor a carga, depois atribua outro valor positivo a carga e exiba com print(carga).",
                    ],
                },
            ],
            "inicial": _ini_2_2,
            "verificar": _ver_2_2,
            "energia_final": _eng_2_2,
            "sucesso": "Reserva atualizada com precisão! Energia: {energia}.",
            "dicas": [
                "Escreva carga = ... uma vez e depois carga = ... novamente com outro número.",
                "Lembre-se de que a última atribuição define o valor atual.",
                "Chame print(carga) para exibir o resultado final.",
            ],
        },
    ],
}