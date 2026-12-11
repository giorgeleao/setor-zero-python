# -*- coding: utf-8 -*-
"""Fase 07: Carga Até o Limite — repetição condicional com while."""
import ast


def _ini_7_1(ctx):
    return {"energia_base": ctx["energia"], "bateria": 0}


def _ver_7_1(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    if not tem_while:
        return "Use um laço while para carregar bateria."
    if "bateria" not in env or not isinstance(env["bateria"], (int, float)) or isinstance(env["bateria"], bool):
        return "Atualize bateria dentro do bloco while."
    if env["bateria"] <= ini["bateria"]:
        return "Faça bateria aumentar dentro do while para o laço avançar e encerrar."
    if not saida.strip():
        return "Exiba o valor final com print(bateria)."
    return None


def _eng_7_1(env, ini, saida):
    return ini["energia_base"] + int(env["bateria"])


def _ini_7_2(ctx):
    return {"energia_base": ctx["energia"], "bateria": 10, "meta": 40}


def _ver_7_2(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    if not tem_while:
        return "Use while bateria < meta: para carregar até a meta."
    if env.get("bateria", 0) < ini["meta"]:
        return f"Leve bateria até pelo menos {ini['meta']} usando o laço while."
    if not saida.strip():
        return "Exiba o resultado com print(bateria)."
    return None


def _eng_7_2(env, ini, saida):
    return ini["energia_base"] + int(env["bateria"])


FASE = {
    "numero": 7,
    "titulo": "Carga Até o Limite",
    "boas_vindas_aria": "O núcleo auxiliar deve carregar enquanto não atingir o nível necessário. Aqui a condição manda no ritmo!",
    "missoes": [
        {
            "titulo": "Carregar com while",
            "objetivo": "Use while bateria < 30: aumentando bateria dentro do laço e exiba com print(bateria).",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "O carregador começa em 0 e precisa subir até alcançar um patamar seguro sem ultrapassar o limite.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "while (do inglês 'enquanto') repete um bloco enquanto uma condição for verdadeira.",
                        "É fundamental alterar a variável da condição dentro do while para que o laço pare ao atingir o alvo.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Enchendo um copo de água até chegar a 3 partes:",
                    ],
                    "exemplo": "agua = 0\nwhile agua < 3:\n    agua += 1\nprint(agua)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva um laço while com bateria, aumente bateria dentro dele e exiba com print(bateria).",
                    ],
                },
            ],
            "inicial": _ini_7_1,
            "verificar": _ver_7_1,
            "energia_final": _eng_7_1,
            "sucesso": "Bateria carregada com controle while! Energia: {energia}.",
            "dicas": [
                "Escreva while bateria < 30: com dois-pontos no fim.",
                "Dentro do while, some em bateria (ex.: bateria += 10).",
                "Fora do laço, use print(bateria).",
            ],
        },
        {
            "titulo": "Atingir a Meta Definida",
            "objetivo": "Use while bateria < meta: até bateria chegar a pelo menos 40 e exiba com print(bateria).",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Agora a ARIA informou meta = 40 e bateria começa em 10. O núcleo só estará pronto quando alcançar a meta.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Comparar uma variável com outra variável (como bateria < meta) torna a regra flexível.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Caminhando até alcançar a meta de passos:",
                    ],
                    "exemplo": "passos = 5\nmeta_passos = 15\nwhile passos < meta_passos:\n    passos += 5\nprint(passos)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use while bateria < meta: aumentando bateria até atingir >= 40 e mostre com print(bateria).",
                    ],
                },
            ],
            "inicial": _ini_7_2,
            "verificar": _ver_7_2,
            "energia_final": _eng_7_2,
            "sucesso": "Meta energética alcançada! Energia: {energia}.",
            "dicas": [
                "Use while bateria < meta: no cabeçalho do laço.",
                "Aumente bateria dentro do bloco até alcançar pelo menos 40.",
                "Exiba o valor final com print(bateria).",
            ],
        },
    ],
}