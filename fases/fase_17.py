# -*- coding: utf-8 -*-
"""Fase 17: Maior e Menor Carga — comparação e busca de extremo em coleção."""
import ast


def _ini_17_1(ctx):
    return {"energia_base": ctx["energia"], "cargas": [18, 64, 31, 92, 47]}


def _ver_17_1(arvore, saida, env, ini):
    tem_loop_ou_max = any(
        isinstance(no, (ast.For, ast.While))
        or (isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id == "max")
        for no in ast.walk(arvore)
    )
    if not tem_loop_ou_max:
        return "Encontre o maior valor de cargas usando um laço for com if ou max(cargas)."
    if str(max(ini["cargas"])) not in saida:
        return f"O maior valor de cargas é {max(ini['cargas'])}; exiba-o com print()."
    return None


def _eng_17_1(env, ini, saida):
    return ini["energia_base"] + 40


def _ini_17_2(ctx):
    return {"energia_base": ctx["energia"], "cargas": [18, 64, 31, 92, 47]}


def _ver_17_2(arvore, saida, env, ini):
    tem_loop_ou_min = any(
        isinstance(no, (ast.For, ast.While))
        or (isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id == "min")
        for no in ast.walk(arvore)
    )
    if not tem_loop_ou_min:
        return "Encontre o menor valor de cargas usando um laço for com if ou min(cargas)."
    if str(min(ini["cargas"])) not in saida:
        return f"O menor valor de cargas é {min(ini['cargas'])}; exiba-o com print()."
    return None


def _eng_17_2(env, ini, saida):
    return ini["energia_base"] + 40


FASE = {
    "numero": 17,
    "titulo": "Maior e Menor Carga",
    "boas_vindas_aria": "Para equilibrar a distribuição, precisamos descobrir qual unidade tem o maior pico e qual tem o menor valor.",
    "missoes": [
        {
            "titulo": "Descobrir o Maior Valor",
            "objetivo": "Encontre o maior valor de cargas ([18, 64, 31, 92, 47]) e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A lista cargas = [18, 64, 31, 92, 47] mostra a demanda de cinco pontos da cidade.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Para achar o maior valor, podemos começar guardando o primeiro item como 'maior até agora' e comparar cada item seguinte com ele.",
                        "O Python também oferece a função pronta max(lista).",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Achando o recorde de pontos em uma sequência:",
                    ],
                    "exemplo": "recordes = [12, 29, 19, 34]\nmaior = recordes[0]\nfor r in recordes:\n    if r > maior:\n        maior = r\nprint(maior)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Encontre o maior valor de cargas e exiba o resultado com print().",
                    ],
                },
            ],
            "inicial": _ini_17_1,
            "verificar": _ver_17_1,
            "energia_final": _eng_17_1,
            "sucesso": "Maior carga identificada na rede! Energia: {energia}.",
            "dicas": [
                "Você pode usar um laço for com if ou chamar max(cargas).",
                "Não esqueça de mostrar o resultado com print(...).",
                "Verifique o nome da lista: cargas.",
            ],
        },
        {
            "titulo": "Descobrir o Menor Valor",
            "objetivo": "Encontre o menor valor de cargas ([18, 64, 31, 92, 47]) e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Agora precisamos localizar o menor valor em cargas para planejar reforço de energia.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "A lógica do menor valor espelha a do maior: trocamos > por < na comparação (ou usamos min(lista)).",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Achando o menor tempo em minutos de uma caminhada:",
                    ],
                    "exemplo": "tempos = [45, 32, 50, 28]\nmenor = tempos[0]\nfor t in tempos:\n    if t < menor:\n        menor = t\nprint(menor)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Encontre o menor valor de cargas e exiba o resultado com print().",
                    ],
                },
            ],
            "inicial": _ini_17_2,
            "verificar": _ver_17_2,
            "energia_final": _eng_17_2,
            "sucesso": "Menor carga localizada com sucesso! Energia: {energia}.",
            "dicas": [
                "Use um laço for com if (trocando > por <) ou min(cargas).",
                "Exiba o resultado com print(...).",
                "Confira a indentação caso use for e if.",
            ],
        },
    ],
}