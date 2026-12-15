# -*- coding: utf-8 -*-
"""Fase 135 — Montar mensagens dinâmicas com f-strings e expressões."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "setor": "Norte", "carga": 85}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use uma f-string (f\"...\") para exibir setor e carga com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "atual": 75, "meta": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use uma f-string com cálculo interno (como {meta - atual} ou {(atual / meta) * 100}) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 135,
    "titulo": "Painel com F-String",
    "conceito_logica": "Interpolação de variáveis e expressões dentro de f-strings",
    "boas_vindas_aria": "Fase 135: f-strings aceitam variáveis e até contas rápidas direto entre chaves.",
    "missoes": [
        {
            "titulo": "Exibir setor e carga formatados com f-string",
            "objetivo": "Use print(f\"{setor}: {carga} MW\") (ou formato semelhante com f-string).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma f-string começa com f antes das aspas e avalia o que está dentro de {}."]},
                {"titulo": "História e contexto", "paragrafos": ["Monte uma linha legível com setor = \"Norte\" e carga = 85."]},
                {"titulo": "Exemplo neutro", "exemplo": 'area = "Sul"\npot = 40\nprint(f"Area {area} com {pot} MW")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use uma f-string com setor e carga e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mensagem com f-string exibida! Energia atual: {energia}.",
            "dicas": ["Coloque f antes das aspas e use {setor} e {carga} dentro de print()."],
        },
        {
            "titulo": "Calcular diferença na f-string entre meta e atual",
            "objetivo": "Use print(f\"Faltam {meta - atual}\") (ou f-string com meta - atual) para exibir o restante.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dentro das chaves {} de uma f-string você pode escrever expressões aritméticas como meta - atual."]},
                {"titulo": "História e contexto", "paragrafos": ["Com atual = 75 e meta = 100, mostre quanto falta para atingir a meta."]},
                {"titulo": "Exemplo neutro", "exemplo": 'feito = 25\nalvo = 50\nprint(f"Restam {alvo - feito}")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use {meta - atual} dentro de uma f-string e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Cálculo dentro da f-string concluído! Energia atual: {energia}.",
            "dicas": ["Escreva print(f\"Faltam {meta - atual}\")."],
        },
    ],
}