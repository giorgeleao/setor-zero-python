# -*- coding: utf-8 -*-
"""Fase 158 — Filtrar e contar registros com dois critérios combinados."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "sensores": [
            {"id": "S1", "temp": 75, "ativo": True},
            {"id": "S2", "temp": 90, "ativo": True},
            {"id": "S3", "temp": 95, "ativo": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre sensores com ativo and temp >= 80 e exiba a lista ou quantidade com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "sensores": [
            {"id": "S1", "temp": 75, "ativo": True},
            {"id": "S2", "temp": 90, "ativo": True},
            {"id": "S3", "temp": 95, "ativo": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'id' dos sensores com ativo and temp >= 80 usando list comprehension e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 158,
    "titulo": "Duplo Critério",
    "conceito_logica": "Aplicar duas condições simultâneas (and) ao filtrar registros",
    "boas_vindas_aria": "Fase 158: combinar 'ativo' com faixa de 'temp' evita alertas de sensores desligados.",
    "missoes": [
        {
            "titulo": "Contar sensores ativos com temp >= 80",
            "objetivo": "Use print(sum(1 for s in sensores if s[\"ativo\"] and s[\"temp\"] >= 80)) para contar.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar s[\"ativo\"] and s[\"temp\"] >= 80 exige que ambas as condições sejam verdadeiras no mesmo registro."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantos sensores em sensores estão ativos e com temperatura >= 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'devs = [{"ok": True, "v": 10}, {"ok": False, "v": 50}]\nprint(sum(1 for d in devs if d["ok"] and d["v"] >= 10))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Conte os sensores com s[\"ativo\"] and s[\"temp\"] >= 80 e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Contagem de duplo critério concluída! Energia atual: {energia}.",
            "dicas": ["Use s[\"ativo\"] and s[\"temp\"] >= 80 na condição de soma."],
        },
        {
            "titulo": "Listar 'id' dos sensores ativos com temp >= 80",
            "objetivo": "Use print([s[\"id\"] for s in sensores if s[\"ativo\"] and s[\"temp\"] >= 80]) para exibir os IDs.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Extrair s[\"id\"] no filtro com duplo critério retorna apenas os identificadores relevantes."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os \"id\" dos sensores ativos com temperatura >= 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'devs = [{"cod": "A", "ok": True, "v": 20}]\nprint([d["cod"] for d in devs if d["ok"] and d["v"] >= 15])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [s[\"id\"] for s in sensores if s[\"ativo\"] and s[\"temp\"] >= 80] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "IDs dos sensores críticos exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([s[\"id\"] for s in sensores if s[\"ativo\"] and s[\"temp\"] >= 80])."],
        },
    ],
}
