# -*- coding: utf-8 -*-
"""Fase 175 — Escrever funções que processam dicionários com segurança."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "painel": {"setor": "Norte", "base": 100, "extra": 25},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que calcule base + extra de um dicionário e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "painel": {"setor": "Norte", "base": 100, "extra": 25},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que retorne 'setor' usando .get('setor', 'Sem setor') e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 175,
    "titulo": "Função Sobre Dicionário",
    "conceito_logica": "Passar dicionários para funções e ler campos com .get() e cálculo direto",
    "boas_vindas_aria": "Fase 175: funções que recebem dicionários centralizam regras de cálculo em um único lugar.",
    "missoes": [
        {
            "titulo": "Calcular total (base + extra) de painel em função",
            "objetivo": "Defina total_painel(p) retornando p.get(\"base\", 0) + p.get(\"extra\", 0), chame com painel e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Receber um dicionário como parâmetro permite ler campos como base e extra e somá-los dentro da função."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de \"base\" e \"extra\" do dicionário painel usando uma função."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def soma_reg(r):\n    return r.get("a", 0) + r.get("b", 0)\n\nprint(soma_reg({"a": 12, "b": 8}))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina total_painel(p), chame com painel e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Total do painel calculado por função! Energia atual: {energia}.",
            "dicas": ["Retorne p.get(\"base\", 0) + p.get(\"extra\", 0) e imprima total_painel(painel)."],
        },
        {
            "titulo": "Ler 'setor' com fallback usando função",
            "objetivo": "Defina nome_setor(p) retornando p.get(\"setor\", \"Indefinido\"), chame com painel e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar .get(chave, padrao) dentro de uma função garante um valor padrão mesmo se a chave faltar."]},
                {"titulo": "História e contexto", "paragrafos": ["Obtenha o \"setor\" de painel por meio de função com valor padrão caso ausente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def rotulo(r):\n    return r.get("rot", "Padrao")\n\nprint(rotulo({"rot": "Z1"}))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina nome_setor(p), chame com painel e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Nome do setor obtido com segurança! Energia atual: {energia}.",
            "dicas": ["Retorne p.get(\"setor\", \"Indefinido\") e chame print(nome_setor(painel))."],
        },
    ],
}
