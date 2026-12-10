# -*- coding: utf-8 -*-
"""Fase 38 - Sentinela e Desempate em Registros."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para ignorar leitura inválida (-1) e atualizar leitura_ok."
    if env.get("leitura_ok") != 84:
        return "Com leitura = 84 (diferente de -1), leitura_ok deve ser 84."
    if saida.strip() != "84":
        return "Exibe leitura_ok com print(leitura_ok)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if com > estrito para manter o primeiro registro em empate."
    if env.get("maior_carga") != 60 or env.get("setor_top") != "Setor 1":
        return "Em empate (60 == 60), > estrito mantém Setor 1 e maior_carga 60."
    if saida.strip() != "Setor 1 60":
        return "Exibe setor_top e maior_carga com print(setor_top, maior_carga)."
    return None


FASE = {
    "numero": 38,
    "titulo": "Integridade de Dados",
    "boas_vindas_aria": "Vamos proteger a base de dados do Setor Zero contra marcadores -1 e trocas indevidas em empates.",
    "missoes": [
        {
            "titulo": "Bloqueando Sentinela -1",
            "objetivo": "Com leitura_ok = 0 e leitura = 84: se leitura != -1, guarda leitura_ok = leitura e exibe print(leitura_ok).",
            "secoes": [
                {
                    "titulo": "Filtrando -1",
                    "paragrafos": [
                        "Testar != -1 garante que o marcador de encerramento não seja gravado como dado comum.",
                    ],
                    "exemplo": "ok = 0\nval = 45\nif val != -1:\n    ok = val\nprint(ok)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "leitura_ok": 0, "leitura": 84},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Integridade de leitura confirmada! Energia atual: {energia}.",
            "dicas": [
                "Escreve if leitura != -1: com dois-pontos.",
                "Dentro do if, faz leitura_ok = leitura.",
                "Exibe print(leitura_ok) ao final.",
            ],
        },
        {
            "titulo": "Desempate por Ordem",
            "objetivo": 'Com setor_top = "Setor 1", maior_carga = 60, candidata = "Setor 2" e carga_nova = 60: se carga_nova > maior_carga atualiza maior_carga e setor_top; exibe print(setor_top, maior_carga).',
            "secoes": [
                {
                    "titulo": "Maior estrito (>) em empates",
                    "paragrafos": [
                        "Com > estrito, valores iguais não substituem quem já estava registrado.",
                    ],
                    "exemplo": 'top = 20\nnome = "A"\nif 20 > top:\n    top = 20\n    nome = "B"\nprint(nome, top)',
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "setor_top": "Setor 1",
                "maior_carga": 60,
                "candidata": "Setor 2",
                "carga_nova": 60,
            },
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 50,
            "sucesso": "Regra de desempate aplicada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Escreve if carga_nova > maior_carga:.",
                "Dentro do if, faz maior_carga = carga_nova e setor_top = candidata.",
                "Exibe print(setor_top, maior_carga).",
            ],
        },
    ],
}