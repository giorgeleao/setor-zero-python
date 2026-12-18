# -*- coding: utf-8 -*-
"""Fase 491 — Higienizar comandos com strip() e upper()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "comandos": ["  sync ", "lock\n", "  boot"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [c.strip().upper() for c in comandos] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "comandos": ["  sync ", "lock\n", "  boot"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba ' '.join(c.strip().upper() for c in comandos) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 491,
    "titulo": "Limpeza de Comando",
    "conceito_logica": "Normalizar entradas com .strip().upper() em lote",
    "boas_vindas_aria": "Fase 491: antes do fechamento final, higienize todos os comandos recebidos.",
    "missoes": [
        {
            "titulo": "Limpar espaços e converter comandos para maiúsculas",
            "objetivo": "Use print([c.strip().upper() for c in comandos]) para exibir os comandos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encadear .strip().upper() remove ruídos de espaço e padroniza o texto."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize comandos = [\"  sync \", \"lock\\n\", \"  boot\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [" ok ", "go\\n"]\nprint([x.strip().upper() for x in xs])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [c.strip().upper() for c in comandos] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Comandos higienizados! Energia atual: {energia}.",
            "dicas": ["Escreva print([c.strip().upper() for c in comandos])."],
        },
        {
            "titulo": "Unir os comandos higienizados em uma única linha",
            "objetivo": "Use print(\" \".join(c.strip().upper() for c in comandos)) para exibir a linha.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar .join() com expressão geradora monta o lote final sem criar lista intermediária."]},
                {"titulo": "História e contexto", "paragrafos": ["Exiba os comandos limpos separados por espaço."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [" ok ", "go\\n"]\nprint(" ".join(x.strip().upper() for x in xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \" \".join(c.strip().upper() for c in comandos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Linha de comando pronta! Energia atual: {energia}.",
            "dicas": ["Escreva print(\" \".join(c.strip().upper() for c in comandos))."],
        },
    ],
}
