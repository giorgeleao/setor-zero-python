# -*- coding: utf-8 -*-
"""Fase 13 - Maior Valor e Recorde."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para comparar valor_atual com maior."
    if env.get("maior") != 88:
        return "Como valor_atual (88) é maior que maior (50), atualiza maior = valor_atual."
    if saida.strip() != "88":
        return "Exibe o maior valor com print(maior)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para verificar se o novo pico supera o recorde atual."
    if env.get("recorde") != 95:
        return "Como pico_b (95) supera pico_a (70) e recorde (60), recorde deve valer 95."
    if saida.strip() != "95":
        return "Exibe recorde com print(recorde)."
    return None


FASE = {
    "numero": 13,
    "titulo": "Picos de Energia",
    "boas_vindas_aria": "Agora vamos ensinar o sistema a guardar o maior valor encontrado durante uma medição.",
    "missoes": [
        {
            "titulo": "Atualizando o Maior",
            "objetivo": "Com maior = 50 e valor_atual = 88, se valor_atual > maior atualiza maior = valor_atual e exibe maior.",
            "secoes": [
                {
                    "titulo": "Guardar o maior valor",
                    "paragrafos": [
                        "Para descobrir o maior valor, mantemos uma variável com o melhor até agora e só trocamos quando surgir algo maior.",
                    ],
                    "exemplo": "recorde = 20\nnovo = 35\nif novo > recorde:\n    recorde = novo\nprint(recorde)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "maior": 50, "valor_atual": 88},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Maior leitura registrada! Energia atual: {energia}.",
            "dicas": [
                "Escreve if valor_atual > maior: com dois-pontos.",
                "Dentro do if, atribui maior = valor_atual.",
                "Fora do if, mostra print(maior).",
            ],
        },
        {
            "titulo": "Novo Recorde do Setor",
            "objetivo": "Com recorde = 60, pico_a = 70 e pico_b = 95, atualiza recorde sempre que o pico for maior que recorde e exibe recorde.",
            "secoes": [
                {
                    "titulo": "Comparações sucessivas",
                    "paragrafos": [
                        "Cada nova leitura pode ser testada em sequência contra recorde.",
                    ],
                    "exemplo": "melhor = 10\na = 25\nb = 18\nif a > melhor:\n    melhor = a\nif b > melhor:\n    melhor = b\nprint(melhor)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "recorde": 60, "pico_a": 70, "pico_b": 95},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Recorde atualizado no painel! Energia atual: {energia}.",
            "dicas": [
                "Testa if pico_a > recorde: e atualiza recorde = pico_a.",
                "Em seguida, testa if pico_b > recorde: e atualiza recorde = pico_b.",
                "Por fim, exibe print(recorde).",
            ],
        },
    ],
}