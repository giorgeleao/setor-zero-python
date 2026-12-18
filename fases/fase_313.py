# -*- coding: utf-8 -*-
"""Fase 313 — Normalizar identificadores com .replace() e .upper()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "setor_07_norte"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Substitua '_' por '-' e deixe em maiúsculas com codigo.replace('_', '-').upper() e print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "codigos": ["setor_07_a", "setor_07_b"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Normaliza todos com [c.replace('_', '-').upper() for c in codigos] e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 313,
    "titulo": "Normalizador de IDs",
    "conceito_logica": "Encadear .replace() e .upper() para padronizar identificadores",
    "boas_vindas_aria": "Fase 313: encadear .replace('_', '-').upper() transforma identificadores brutos em padrão.",
    "missoes": [
        {
            "titulo": "Normalizar codigo ('setor_07_norte') para maiúsculas com '-'",
            "objetivo": "Use print(codigo.replace(\"_\", \"-\").upper()) para exibir o ID.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encadear .replace(\"_\", \"-\").upper() troca underscores por hífens e converte para maiúsculas."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize codigo = \"setor_07_norte\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "rota_01"\nprint(s.replace("_", "-").upper())'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba codigo.replace(\"_\", \"-\").upper() usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "ID normalizado com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print(codigo.replace(\"_\", \"-\").upper())."],
        },
        {
            "titulo": "Normalizar todos os itens de codigos em lista",
            "objetivo": "Use print([c.replace(\"_\", \"-\").upper() for c in codigos]) para exibir os IDs.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar a normalização dentro de uma compreensão padroniza toda a lista de IDs."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize os códigos em codigos = [\"setor_07_a\", \"setor_07_b\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["rota_01", "rota_02"]\nprint([x.replace("_", "-").upper() for x in xs])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [c.replace(\"_\", \"-\").upper() for c in codigos] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista de IDs normalizada! Energia atual: {energia}.",
            "dicas": ["Escreva print([c.replace(\"_\", \"-\").upper() for c in codigos])."],
        },
    ],
}
