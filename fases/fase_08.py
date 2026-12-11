# -*- coding: utf-8 -*-
"""Fase 08: Portão de Pressão e Válvula — operadores lógicos and e or."""
import ast


def _ini_8_1(ctx):
    return {"energia_base": ctx["energia"], "pressao": 5, "valvula_aberta": 1}


def _ver_8_1(arvore, saida, env, ini):
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    tem_boolop = any(isinstance(no, ast.BoolOp) for no in ast.walk(arvore))
    if not tem_if or not tem_boolop:
        return "Use um if combinando duas condições com 'and' ou 'or'."
    if not saida.strip():
        return "Exiba uma mensagem com print()."
    return None


def _eng_8_1(env, ini, saida):
    return ini["energia_base"] + 30


def _ini_8_2(ctx):
    return {"energia_base": ctx["energia"], "pressao": 0, "valvula_aberta": 1}


def _ver_8_2(arvore, saida, env, ini):
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    tem_boolop = any(isinstance(no, ast.BoolOp) for no in ast.walk(arvore))
    if not tem_if or not tem_boolop:
        return "Use um if com 'and' ou 'or' para avaliar pressao e valvula_aberta."
    if not saida.strip():
        return "Exiba uma mensagem com print()."
    return None


def _eng_8_2(env, ini, saida):
    return ini["energia_base"] + 35


FASE = {
    "numero": 8,
    "titulo": "Portão de Pressão e Válvula",
    "boas_vindas_aria": "O duto principal exige checagem dupla antes de abrir. Vamos combinar condições com lógica booleana.",
    "missoes": [
        {
            "titulo": "Condição Dupla com and",
            "objetivo": "Use if com 'and' verificando pressao e valvula_aberta e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Para o fluxo seguir seguro, a pressão precisa estar positiva e a válvula precisa estar aberta.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "and (do inglês 'e') exige que as duas condições sejam verdadeiras ao mesmo tempo.",
                        "Para testar igualdade em Python, usamos dois sinais de igual: ==.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Decidindo se dá para sair para caminhar no parque:",
                    ],
                    "exemplo": 'sol = 1\ntempo_livre = 1\nif sol == 1 and tempo_livre == 1:\n    print("Hora de caminhar")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use if com and avaliando pressao e valvula_aberta e exiba uma mensagem com print().",
                    ],
                },
            ],
            "inicial": _ini_8_1,
            "verificar": _ver_8_1,
            "energia_final": _eng_8_1,
            "sucesso": "Checagem com 'and' concluída no duto! Energia: {energia}.",
            "dicas": [
                "Escreva duas comparações separadas pela palavra and na linha do if.",
                "Use == para checar se valvula_aberta é igual a 1.",
                "Coloque print(...) indentado dentro do bloco.",
            ],
        },
        {
            "titulo": "Alerta Alternativo com or",
            "objetivo": "Use if com 'or' avaliando pressao e valvula_aberta (agora com pressao = 0) e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A leitura mudou: pressao está em 0 e valvula_aberta está em 1. Em alertas, às vezes basta uma condição ocorrer para avisar.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "or (do inglês 'ou') é verdadeiro quando pelo menos uma das condições é verdadeira.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Avisando se faltou pão ou leite na dispensa:",
                    ],
                    "exemplo": 'falta_pao = 1\nfalta_leite = 0\nif falta_pao == 1 or falta_leite == 1:\n    print("Passar na padaria")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use if com or (ou and) verificando pressao e valvula_aberta e exiba com print().",
                    ],
                },
            ],
            "inicial": _ini_8_2,
            "verificar": _ver_8_2,
            "energia_final": _eng_8_2,
            "sucesso": "Alerta do duto configurado! Energia: {energia}.",
            "dicas": [
                "Use or para testar se ao menos uma condição é verdadeira.",
                "Termine a linha do if com : e indente o print().",
                "Confira os nomes pressao e valvula_aberta.",
            ],
        },
    ],
}