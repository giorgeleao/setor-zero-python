# -*- coding: utf-8 -*-
"""Fase 26 - Médias Filtradas por Setor."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para filtrar apenas quando setor == 'Solar'."
    if env.get("soma_solar") != 180 or env.get("qtd_solar") != 3:
        return "Com soma_solar = 120, qtd_solar = 2 e carga = 60, soma_solar vira 180 e qtd_solar vira 3."
    if saida.strip() != "60":
        return "Calcula media = soma_solar // qtd_solar (180 // 3 = 60) e exibe media."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para filtrar apenas quando setor == 'Eolico'."
    if env.get("soma_eolico") != 160 or env.get("qtd_eolico") != 2:
        return "Com soma_eolico = 90, qtd_eolico = 1 e carga = 70, soma_eolico vira 160 e qtd_eolico vira 2."
    if saida.strip() != "80":
        return "Calcula media = soma_eolico // qtd_eolico (160 // 2 = 80) e exibe media."
    return None


FASE = {
    "numero": 26,
    "titulo": "Médias por Fonte",
    "boas_vindas_aria": "Vamos calcular médias separadas para cada fonte de energia do Setor Zero.",
    "missoes": [
        {
            "titulo": "Média Solar",
            "objetivo": 'Com soma_solar = 120, qtd_solar = 2, setor = "Solar" e carga = 60: se setor == "Solar" soma carga em soma_solar e 1 em qtd_solar; calcula media = soma_solar // qtd_solar e exibe media.',
            "secoes": [
                {
                    "titulo": "Média de fonte específica",
                    "paragrafos": [
                        "Atualiza a soma e a contagem apenas quando o setor corresponder ao filtro.",
                    ],
                    "exemplo": 's = 50\nq = 1\nif f == "A":\n    s += 50\n    q += 1\nm = s // q\nprint(m)',
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "soma_solar": 120,
                "qtd_solar": 2,
                "setor": "Solar",
                "carga": 60,
            },
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Média da fonte solar calculada! Energia atual: {energia}.",
            "dicas": [
                'Dentro de if setor == "Solar":, faz soma_solar += carga e qtd_solar += 1.',
                "Calcula media = soma_solar // qtd_solar.",
                "Exibe print(media).",
            ],
        },
        {
            "titulo": "Média Eólica",
            "objetivo": 'Com soma_eolico = 90, qtd_eolico = 1, setor = "Eolico" e carga = 70: se setor == "Eolico" soma carga em soma_eolico e 1 em qtd_eolico; calcula media = soma_eolico // qtd_eolico e exibe media.',
            "secoes": [
                {
                    "titulo": "Repetindo o padrão com segurança",
                    "paragrafos": [
                        "Atenção à escrita do texto em aspas: \"Eolico\".",
                    ],
                    "exemplo": 's = 40\nq = 1\nif f == "B":\n    s += 60\n    q += 1\nm = s // q\nprint(m)',
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "soma_eolico": 90,
                "qtd_eolico": 1,
                "setor": "Eolico",
                "carga": 70,
            },
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Média da fonte eólica registrada! Energia atual: {energia}.",
            "dicas": [
                'Compara setor == "Eolico" no if.',
                "Atualiza soma_eolico e qtd_eolico dentro do if.",
                "Calcula media = soma_eolico // qtd_eolico e mostra print(media).",
            ],
        },
    ],
}