# -*- coding: utf-8 -*-
"""Setor Zero - servidor web local com módulos de fases, trilha, álbum e evolução da cidade.
Salvo em: E:\\Projetos\\setor_zero_python\\setor_zero_python_web.py
Execução: python setor_zero_python_web.py   ->   http://localhost:8080
"""
import ast
import importlib.util
import json
import re
import threading
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST, PORTA = "0.0.0.0", 8080
BASE_DIR = Path(__file__).parent
PASTA_FASES = BASE_DIR / "fases"
ARQUIVO_SAVE = BASE_DIR / "progresso_setor_zero.json"
ARQUIVO_TRILHA = BASE_DIR / "trilha.html"
ARQUIVO_FASE = BASE_DIR / "fase.html"
ARQUIVO_ALBUM = BASE_DIR / "album.html"
ARQUIVO_INDEX_LEGADO = BASE_DIR / "index.html"

TAMANHO_BLOCO_SETOR = 50
META_FASES_INICIAL = 500

LIMITE_CODIGO = 1600      # caracteres
LIMITE_CORPO = 8192       # bytes
LIMITE_NUMERO = 10 ** 12
LIMITE_TEXTO = 1000
LIMITE_PASSOS_LOOP = 200
LIMITE_ITENS_COLECAO = 100
LIMITE_HISTORICO_FASE = 50

CATALOGO_ESTRUTURAS = [
    "Postes de Luz Neon",
    "Gerador Solar",
    "Torre de Dados",
    "Relé de Transmissão",
    "Estação Térmica",
    "Setor Residencial Norte",
    "Parque de Energia",
    "Centro de Dados",
    "Via Expressa Neon",
    "Núcleo Metropolitano",
]

PALETAS_CIDADE_500 = [
    {
        "fundo": "#070a14",
        "painel": "#0e1424",
        "borda": "#213252",
        "ciano": "#25e2ff",
        "ouro": "#f4b740",
        "verde": "#4ce89a",
        "rosa": "#ff2bd6",
    },
    {
        "fundo": "#061214",
        "painel": "#0c2024",
        "borda": "#1b444d",
        "ciano": "#2ef2d0",
        "ouro": "#ffd166",
        "verde": "#70f89a",
        "rosa": "#ff5ca8",
    },
    {
        "fundo": "#12091c",
        "painel": "#1e102e",
        "borda": "#3c205c",
        "ciano": "#c084fc",
        "ouro": "#fbbf24",
        "verde": "#34d399",
        "rosa": "#f472b6",
    },
    {
        "fundo": "#140d07",
        "painel": "#24170c",
        "borda": "#4d3119",
        "ciano": "#38bdf8",
        "ouro": "#facc15",
        "verde": "#4ade80",
        "rosa": "#fb7185",
    },
    {
        "fundo": "#07101f",
        "painel": "#0e1d36",
        "borda": "#1e3a66",
        "ciano": "#60a5fa",
        "ouro": "#f59e0b",
        "verde": "#2dd4bf",
        "rosa": "#e879f9",
    },
]

CATALOGO_SETORES_BASE = [
    {
        "codigo": "SETOR 01",
        "nome": "Cidade 01 — Setor Zero",
        "figurinha_titulo": "Figurinha: Cidade 01 Finalizada",
        "resumo": "Figurinha da Cidade 01 concluída ao fechar as fases 1–50. Cada fase traz um novo conceito de lógica em Python.",
        "tema": "neon_classico",
    },
    {
        "codigo": "SETOR 02",
        "nome": "Cidade 02 — Malha Conectada",
        "figurinha_titulo": "Figurinha: Cidade 02 Finalizada",
        "resumo": "Figurinha da Cidade 02 concluída ao fechar as fases 51–100. Nova identidade visual e lógica inédita a cada fase.",
        "tema": "malha_esmeralda",
    },
    {
        "codigo": "SETOR 03",
        "nome": "Cidade 03 — Núcleo Violeta",
        "figurinha_titulo": "Figurinha: Cidade 03 Finalizada",
        "resumo": "Figurinha da Cidade 03 concluída ao fechar as fases 101–150. Automação, estruturas e lógica progressiva.",
        "tema": "nucleo_violeta",
    },
    {
        "codigo": "SETOR 04",
        "nome": "Cidade 04 — Horizonte Solar",
        "figurinha_titulo": "Figurinha: Cidade 04 Finalizada",
        "resumo": "Figurinha da Cidade 04 concluída ao fechar as fases 151–200. Nova cidade com cores próprias e novos padrões.",
        "tema": "horizonte_solar",
    },
    {
        "codigo": "SETOR 05",
        "nome": "Cidade 05 — Porto de Dados",
        "figurinha_titulo": "Figurinha: Cidade 05 Finalizada",
        "resumo": "Figurinha da Cidade 05 concluída ao fechar as fases 201–250. Organização de dados e lógica passo a passo.",
        "tema": "porto_safira",
    },
    {
        "codigo": "SETOR 06",
        "nome": "Cidade 06 — Torre de Controle",
        "figurinha_titulo": "Figurinha: Cidade 06 Finalizada",
        "resumo": "Figurinha da Cidade 06 concluída ao fechar as fases 251–300. Regras, decisões e novos recursos em Python.",
        "tema": "torre_controle",
    },
    {
        "codigo": "SETOR 07",
        "nome": "Cidade 07 — Distrito de Luz",
        "figurinha_titulo": "Figurinha: Cidade 07 Finalizada",
        "resumo": "Figurinha da Cidade 07 concluída ao fechar as fases 301–350. Fluxos, métricas e raciocínio lógico.",
        "tema": "distrito_luz",
    },
    {
        "codigo": "SETOR 08",
        "nome": "Cidade 08 — Cidadela Digital",
        "figurinha_titulo": "Figurinha: Cidade 08 Finalizada",
        "resumo": "Figurinha da Cidade 08 concluída ao fechar as fases 351–400. Padrões de código e resolução de problemas.",
        "tema": "cidadela_digital",
    },
    {
        "codigo": "SETOR 09",
        "nome": "Cidade 09 — Fronteira Alta",
        "figurinha_titulo": "Figurinha: Cidade 09 Finalizada",
        "resumo": "Figurinha da Cidade 09 concluída ao fechar as fases 401–450. Composição lógica e desafios crescentes.",
        "tema": "fronteira_alta",
    },
    {
        "codigo": "SETOR 10",
        "nome": "Cidade 10 — Metrópole Final",
        "figurinha_titulo": "Figurinha: Cidade 10 Finalizada",
        "resumo": "Figurinha da Cidade 10 concluída ao fechar as fases 451–500. Consolidação do ciclo das 500 fases.",
        "tema": "metropole_final",
    },
]

TRAVA = threading.Lock()
TENTATIVAS = {"chave": "", "quantidade": 0}


def construir_catalogo_setores(total_fases_planejadas):
    """Gera cidades/setores de 50 fases (1 a 500)."""
    total_fases = max(META_FASES_INICIAL, int(total_fases_planejadas or 0))
    qtd_setores = max(
        len(CATALOGO_SETORES_BASE),
        (total_fases + TAMANHO_BLOCO_SETOR - 1) // TAMANHO_BLOCO_SETOR,
    )
    setores = []
    for idx in range(qtd_setores):
        inicio = idx * TAMANHO_BLOCO_SETOR + 1
        fim = (idx + 1) * TAMANHO_BLOCO_SETOR
        if idx < len(CATALOGO_SETORES_BASE):
            base = CATALOGO_SETORES_BASE[idx]
            codigo = base["codigo"]
            nome = base["nome"]
            figurinha_titulo = base["figurinha_titulo"]
            resumo = base["resumo"]
            tema = base["tema"]
        else:
            num_setor = idx + 1
            codigo = f"SETOR {num_setor:02d}"
            nome = f"Cidade {num_setor:02d} — Expansão {num_setor}"
            figurinha_titulo = f"Figurinha: Cidade {num_setor:02d} Finalizada"
            resumo = f"Figurinha da Cidade {num_setor:02d} concluída ao fechar as fases {inicio}–{fim}."
            tema = "expansao_500_mais"

        paleta = PALETAS_CIDADE_500[idx % len(PALETAS_CIDADE_500)]
        setores.append({
            "indice": idx,
            "numero": idx + 1,
            "codigo": codigo,
            "nome": nome,
            "figurinha_titulo": figurinha_titulo,
            "resumo": resumo,
            "tema": tema,
            "paleta": paleta,
            "fase_inicio": inicio,
            "fase_fim": fim,
            "total_fases_setor": TAMANHO_BLOCO_SETOR,
            "carta_id": f"figurinha_cidade_{idx + 1:02d}",
            "imagem_carta": f"/assets/figurinhas/cidade_{idx + 1:02d}.png",
        })
    return setores


# ---------- Carregamento automático de fases (fases/fase_XX.py) ----------
def _extrair_ordem_arquivo(caminho):
    m = re.search(r"(\d+)", caminho.stem)
    return (int(m.group(1)) if m else 999999, caminho.name)


def carregar_fases():
    """Carrega módulos fase_*.py da pasta fases/ sem exigir alterar o servidor."""
    PASTA_FASES.mkdir(parents=True, exist_ok=True)
    arquivos = sorted(PASTA_FASES.glob("fase_*.py"), key=_extrair_ordem_arquivo)
    fases_carregadas = []
    for idx_arq, caminho in enumerate(arquivos, start=1):
        nome_modulo = f"setor_zero_fase_{caminho.stem}_{idx_arq}"
        spec = importlib.util.spec_from_file_location(nome_modulo, caminho)
        if not spec or not spec.loader:
            continue
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        fase_raw = getattr(modulo, "FASE", None)
        if not isinstance(fase_raw, dict) or not fase_raw.get("missoes"):
            continue
        fase = dict(fase_raw)
        fase["numero"] = int(fase.get("numero", idx_arq))
        fase["titulo"] = str(fase.get("titulo", f"Fase {fase['numero']}"))
        fase["conceito_logica"] = str(
            fase.get("conceito_logica")
            or fase.get("topico_python")
            or f"Novo passo de lógica em Python — Fase {fase['numero']}"
        )
        fase["boas_vindas_aria"] = str(
            fase.get(
                "boas_vindas_aria",
                "Bem-vindo ao Setor Zero! A cada 50 fases a cidade muda de cara e cada fase apresenta um conceito novo de lógica em Python.",
            )
        )
        fases_carregadas.append(fase)
    fases_carregadas.sort(key=lambda f: f["numero"])
    return fases_carregadas


FASES = carregar_fases()
SETORES = construir_catalogo_setores(max(META_FASES_INICIAL, len(FASES)))


def _proximo_numero_fase(num_atual):
    for idx, f in enumerate(FASES):
        if f["numero"] == num_atual and idx + 1 < len(FASES):
            return FASES[idx + 1]["numero"]
    return None


def _setor_da_fase(num_fase):
    for s in SETORES:
        if s["fase_inicio"] <= num_fase <= s["fase_fim"]:
            return s
    return SETORES[0] if SETORES else None


# ---------- Estado e gravação em JSON ----------
def novo_estado():
    return {
        "nivel": 1,
        "energia": 0,
        "missoes_concluidas": 0,
        "melhorias_totais": 0,
        "estruturas": [],
        "introducao_vista": False,
        "fase_desbloqueada": 1,
        "fases_concluidas": [],
        "fase_selecionada": 1,
        "progresso_por_fase": {},
        "historico_por_fase": {},
        "cartas_desbloqueadas": [],
        "celebracao_pendente": None,
    }


def _normalizar_historico(hist_raw):
    if not isinstance(hist_raw, dict):
        return {}
    limpo = {}
    for chave_f, entradas in hist_raw.items():
        if not isinstance(entradas, list):
            continue
        itens_validos = []
        for item in entradas[-LIMITE_HISTORICO_FASE:]:
            if isinstance(item, dict):
                itens_validos.append({
                    "horario": str(item.get("horario", "")),
                    "missao_numero": int(item.get("missao_numero", 1) or 1),
                    "missao_titulo": str(item.get("missao_titulo", "")),
                    "codigo": str(item.get("codigo", "")),
                    "saida": str(item.get("saida", "")),
                    "ok": bool(item.get("ok", False)),
                    "mensagem": str(item.get("mensagem", "")),
                    "dica": str(item.get("dica", "")),
                    "linha": item.get("linha"),
                })
        limpo[str(chave_f)] = itens_validos
    return limpo


def _registrar_historico_fase(estado, f_num, registro):
    hist = estado.setdefault("historico_por_fase", {})
    chave = str(f_num)
    lista = hist.setdefault(chave, [])
    lista.append(registro)
    if len(lista) > LIMITE_HISTORICO_FASE:
        del lista[:-LIMITE_HISTORICO_FASE]


def _normalizar_estado(estado):
    numeros_fases_reais = [f["numero"] for f in FASES]
    max_fase_planejada = SETORES[-1]["fase_fim"] if SETORES else META_FASES_INICIAL
    numeros_validos = sorted(set(numeros_fases_reais + list(range(1, max_fase_planejada + 1)))) or [1]
    primeira_fase = numeros_validos[0]

    concluidas = sorted({
        int(x) for x in estado.get("fases_concluidas", [])
        if isinstance(x, int) and not isinstance(x, bool) and x in numeros_validos
    })

    prog_raw = estado.get("progresso_por_fase", {})
    prog_limpo = {}
    for fase in FASES:
        f_num = int(fase["numero"])
        chave_f = str(f_num)
        qtd_m = len(fase["missoes"])
        item = prog_raw.get(chave_f, {}) if isinstance(prog_raw, dict) else {}
        mc = item.get("missoes_concluidas", 0) if isinstance(item, dict) else 0
        if not isinstance(mc, int) or isinstance(mc, bool):
            mc = 0
        mc = max(0, min(qtd_m, mc))
        if f_num in concluidas and mc < qtd_m:
            mc = qtd_m
        elif qtd_m > 0 and mc >= qtd_m and f_num not in concluidas:
            concluidas.append(f_num)
            concluidas = sorted(set(concluidas))
        en = item.get("energia", estado.get("energia", 0)) if isinstance(item, dict) else estado.get("energia", 0)
        if isinstance(en, bool) or not isinstance(en, (int, float)):
            en = 0
        prog_limpo[chave_f] = {"missoes_concluidas": mc, "energia": en}

    if isinstance(prog_raw, dict):
        for chave_extra, val_extra in prog_raw.items():
            if chave_extra not in prog_limpo and isinstance(val_extra, dict):
                mc_ex = val_extra.get("missoes_concluidas", 0)
                en_ex = val_extra.get("energia", estado.get("energia", 0))
                if isinstance(mc_ex, int) and not isinstance(mc_ex, bool):
                    prog_limpo[chave_extra] = {
                        "missoes_concluidas": max(0, mc_ex),
                        "energia": en_ex if (isinstance(en_ex, (int, float)) and not isinstance(en_ex, bool)) else 0,
                    }

    desbloq_raw = estado.get("fase_desbloqueada", primeira_fase)
    if isinstance(desbloq_raw, bool) or not isinstance(desbloq_raw, int):
        desbloq = primeira_fase
    else:
        desbloq = max(primeira_fase, min(max(numeros_validos), desbloq_raw))

    for f_c in concluidas:
        prox = _proximo_numero_fase(f_c)
        if prox is not None:
            desbloq = max(desbloq, prox)
        elif f_c + 1 <= max_fase_planejada:
            desbloq = max(desbloq, f_c + 1)

    if desbloq not in numeros_validos:
        desbloq = primeira_fase

    sel_raw = estado.get("fase_selecionada", desbloq)
    if isinstance(sel_raw, bool) or not isinstance(sel_raw, int) or sel_raw not in numeros_validos:
        sel = desbloq
    else:
        sel = sel_raw

    concluidas_set = set(concluidas)
    cartas_concluidas = {
        setor["numero"]
        for setor in SETORES
        if set(range(setor["fase_inicio"], setor["fase_fim"] + 1)).issubset(concluidas_set)
    }

    mc_total = max(0, int(estado.get("missoes_concluidas", 0)))
    melhorias = estado.get("melhorias_totais", mc_total)
    if isinstance(melhorias, bool) or not isinstance(melhorias, (int, float)):
        melhorias = mc_total
    melhorias = max(0, int(melhorias), mc_total)

    qtd_estr = min(len(CATALOGO_ESTRUTURAS), melhorias)
    estado["fase_desbloqueada"] = desbloq
    estado["fases_concluidas"] = concluidas
    estado["fase_selecionada"] = sel
    estado["progresso_por_fase"] = prog_limpo
    estado["historico_por_fase"] = _normalizar_historico(estado.get("historico_por_fase", {}))
    estado["missoes_concluidas"] = mc_total
    estado["melhorias_totais"] = melhorias
    estado["nivel"] = melhorias + 1
    estado["estruturas"] = CATALOGO_ESTRUTURAS[:qtd_estr]
    estado["cartas_desbloqueadas"] = sorted(cartas_concluidas)
    if estado.get("celebracao_pendente") is not None and not isinstance(estado.get("celebracao_pendente"), dict):
        estado["celebracao_pendente"] = None
    return estado


def carregar():
    estado = novo_estado()
    try:
        dados = json.loads(ARQUIVO_SAVE.read_text(encoding="utf-8"))
        for chave, padrao in estado.items():
            if chave in dados and (padrao is None or isinstance(dados[chave], type(padrao))):
                estado[chave] = dados[chave]
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        pass
    return _normalizar_estado(estado)


def salvar(estado):
    _normalizar_estado(estado)
    try:
        ARQUIVO_SAVE.parent.mkdir(parents=True, exist_ok=True)
        ARQUIVO_SAVE.write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding="utf-8")
        return True
    except OSError:
        return False


# ---------- Avaliador seguro (não usa exec nem eval) ----------
class ErroJogo(Exception):
    """Erro com mensagem curta e, quando possível, a linha do código."""

    def __init__(self, mensagem, linha=None):
        super().__init__(mensagem)
        self.linha = linha


class _RetornoFuncao(Exception):
    def __init__(self, valor):
        super().__init__()
        self.valor = valor


class _ContinuarLaco(Exception):
    pass


class _FuncaoUsuario:
    def __init__(self, params, corpo):
        self.params = params
        self.corpo = corpo


def valor_numerico(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _validar_numero(v):
    if valor_numerico(v) and abs(v) > LIMITE_NUMERO:
        raise ErroJogo("O número ficou grande demais para esta fase.")
    return v


def _comparar(esq, op, dire):
    if isinstance(op, ast.Eq):
        return esq == dire
    if isinstance(op, ast.NotEq):
        return esq != dire
    if isinstance(op, ast.In):
        if isinstance(dire, (str, list, tuple, dict, set)):
            return esq in dire
        raise ErroJogo("Use 'in' com texto, lista ou dicionário.")
    if isinstance(op, ast.NotIn):
        if isinstance(dire, (str, list, tuple, dict, set)):
            return esq not in dire
        raise ErroJogo("Use 'not in' com texto, lista ou dicionário.")
    if isinstance(op, ast.Lt):
        if valor_numerico(esq) and valor_numerico(dire):
            return esq < dire
        raise ErroJogo("Use < apenas para comparar números.")
    if isinstance(op, ast.LtE):
        if valor_numerico(esq) and valor_numerico(dire):
            return esq <= dire
        raise ErroJogo("Use <= apenas para comparar números.")
    if isinstance(op, ast.Gt):
        if valor_numerico(esq) and valor_numerico(dire):
            return esq > dire
        raise ErroJogo("Use > apenas para comparar números.")
    if isinstance(op, ast.GtE):
        if valor_numerico(esq) and valor_numerico(dire):
            return esq >= dire
        raise ErroJogo("Use >= apenas para comparar números.")
    raise ErroJogo("Este tipo de comparação não é permitido nesta fase.")


def _chamar_funcao_builtin(nome_fn, args, env, funcoes, saida):
    if nome_fn == "range":
        if not (1 <= len(args) <= 3):
            raise ErroJogo("Use range(fim) ou range(inicio, fim).")
        if not all(isinstance(p, int) and not isinstance(p, bool) for p in args):
            raise ErroJogo("Os valores dentro de range() devem ser números inteiros.")
        if any(abs(p) > LIMITE_PASSOS_LOOP for p in args):
            raise ErroJogo(f"Use um limite de até {LIMITE_PASSOS_LOOP} repetições nesta fase.")
        return list(range(*args))

    if nome_fn == "type":
        if len(args) != 1:
            raise ErroJogo("Use type(valor) com um argumento.")
        return type(args[0])

    if nome_fn == "int":
        if len(args) != 1:
            raise ErroJogo("Use int(valor) com um argumento.")
        alvo = args[0]
        if isinstance(alvo, bool):
            raise ErroJogo("Não é possível converter booleano diretamente com int().")
        if isinstance(alvo, str):
            limpo = alvo.strip()
            try:
                return _validar_numero(int(limpo))
            except ValueError:
                raise ErroJogo(f"Não foi possível converter '{alvo}' para inteiro.")
        if isinstance(alvo, (int, float)):
            return _validar_numero(int(alvo))
        raise ErroJogo("Use int() apenas com número ou texto de número.")

    if nome_fn == "str":
        if len(args) != 1:
            raise ErroJogo("Use str(valor) com um argumento.")
        texto = str(args[0])
        if len(texto) > LIMITE_TEXTO:
            raise ErroJogo("O texto gerado ultrapassou o limite da fase.")
        return texto

    if nome_fn == "len":
        if len(args) != 1 or not isinstance(args[0], (str, list, tuple, dict, set)):
            raise ErroJogo("Use len() em um texto, lista ou dicionário.")
        return len(args[0])

    if nome_fn == "round":
        if len(args) == 1 and valor_numerico(args[0]):
            return _validar_numero(round(args[0]))
        if len(args) == 2 and valor_numerico(args[0]) and isinstance(args[1], int) and not isinstance(args[1], bool):
            if abs(args[1]) > 10:
                raise ErroJogo("Informe até 10 casas decimais em round().")
            return _validar_numero(round(args[0], args[1]))
        raise ErroJogo("Use round(numero) ou round(numero, casas).")

    if nome_fn == "abs":
        if len(args) != 1 or not valor_numerico(args[0]):
            raise ErroJogo("Use abs(numero) com um número.")
        return _validar_numero(abs(args[0]))

    if nome_fn == "max":
        if not args:
            raise ErroJogo("Informe valores para max().")
        if len(args) == 1 and isinstance(args[0], list) and args[0]:
            if all(valor_numerico(x) for x in args[0]):
                return _validar_numero(max(args[0]))
        if all(valor_numerico(x) for x in args):
            return _validar_numero(max(args))
        raise ErroJogo("Use max() com números.")

    if nome_fn == "min":
        if not args:
            raise ErroJogo("Informe valores para min().")
        if len(args) == 1 and isinstance(args[0], list) and args[0]:
            if all(valor_numerico(x) for x in args[0]):
                return _validar_numero(min(args[0]))
        if all(valor_numerico(x) for x in args):
            return _validar_numero(min(args))
        raise ErroJogo("Use min() com números.")

    return None


def _invocar_funcao_usuario(fn, args, env, funcoes, saida):
    if len(args) != len(fn.params):
        raise ErroJogo(f"A função esperava {len(fn.params)} argumento(s), mas recebeu {len(args)}.")
    env_local = dict(env)
    for nome_param, val_arg in zip(fn.params, args):
        env_local[nome_param] = val_arg
    try:
        _executar_bloco(fn.corpo, env_local, saida, funcoes)
        return env_local.get("resultado", None)
    except _RetornoFuncao as ret:
        env["resultado"] = ret.valor
        return ret.valor


def _chamar_metodo(receptor, metodo, args):
    if isinstance(receptor, str):
        if metodo == "upper" and len(args) == 0:
            return receptor.upper()
        if metodo == "lower" and len(args) == 0:
            return receptor.lower()
        if metodo == "strip" and len(args) == 0:
            return receptor.strip()
        if metodo == "replace" and len(args) == 2 and all(isinstance(a, str) for a in args):
            novo = receptor.replace(args[0], args[1])
            if len(novo) > LIMITE_TEXTO:
                raise ErroJogo("O texto resultante ultrapassou o limite da fase.")
            return novo
        raise ErroJogo(f"O método .{metodo}() não é permitido em textos nesta fase.")

    if isinstance(receptor, list):
        if metodo == "append" and len(args) == 1:
            if len(receptor) >= LIMITE_ITENS_COLECAO:
                raise ErroJogo("A lista atingiu o limite de itens desta fase.")
            receptor.append(args[0])
            return None
        raise ErroJogo(f"O método .{metodo}() não é permitido em listas nesta fase.")

    raise ErroJogo(f"O método .{metodo}() não é suportado neste tipo de dado.")


def avaliar(no, env, funcoes=None, saida=None):
    funcoes = funcoes if funcoes is not None else {}
    saida = saida if saida is not None else []

    if isinstance(no, ast.Constant):
        if isinstance(no.value, bool) or not isinstance(no.value, (int, float, str)):
            raise ErroJogo("Use apenas números ou textos entre aspas.")
        return no.value

    if isinstance(no, ast.JoinedStr):
        partes = []
        for item in no.values:
            if isinstance(item, ast.Constant) and isinstance(item.value, str):
                partes.append(item.value)
            elif isinstance(item, ast.FormattedValue):
                if item.format_spec is not None or item.conversion not in (-1, 115):
                    raise ErroJogo("Formatação avançada de f-string não é necessária nesta fase.")
                val = avaliar(item.value, env, funcoes, saida)
                partes.append(str(val))
            else:
                raise ErroJogo("Trecho de f-string não suportado nesta fase.")
        texto = "".join(partes)
        if len(texto) > LIMITE_TEXTO:
            raise ErroJogo("O texto montado ultrapassou o limite da fase.")
        return texto

    if isinstance(no, ast.List):
        if len(no.elts) > LIMITE_ITENS_COLECAO:
            raise ErroJogo("A lista tem itens demais para esta fase.")
        return [avaliar(el, env, funcoes, saida) for el in no.elts]

    if isinstance(no, ast.Dict):
        if len(no.keys) > LIMITE_ITENS_COLECAO:
            raise ErroJogo("O dicionário tem itens demais para esta fase.")
        dicionario = {}
        for k_no, v_no in zip(no.keys, no.values):
            if k_no is None:
                raise ErroJogo("Desempacotamento de dicionário não é permitido nesta fase.")
            chave = avaliar(k_no, env, funcoes, saida)
            if not isinstance(chave, (str, int, float)) or isinstance(chave, bool):
                raise ErroJogo("Use texto ou número como chave do dicionário.")
            dicionario[chave] = avaliar(v_no, env, funcoes, saida)
        return dicionario

    if isinstance(no, ast.Subscript):
        alvo = avaliar(no.value, env, funcoes, saida)
        fatia = no.slice
        if isinstance(fatia, ast.Slice):
            if fatia.step is not None:
                raise ErroJogo("Use fatiamento simples como texto[:3] ou texto[1:4].")
            inicio = avaliar(fatia.lower, env, funcoes, saida) if fatia.lower is not None else None
            fim = avaliar(fatia.upper, env, funcoes, saida) if fatia.upper is not None else None
            if inicio is not None and (not isinstance(inicio, int) or isinstance(inicio, bool)):
                raise ErroJogo("O início do fatiamento deve ser um número inteiro.")
            if fim is not None and (not isinstance(fim, int) or isinstance(fim, bool)):
                raise ErroJogo("O fim do fatiamento deve ser um número inteiro.")
            if isinstance(alvo, (str, list)):
                return alvo[inicio:fim]
            raise ErroJogo("Fatiamento só funciona com texto ou lista.")
        indice = avaliar(fatia, env, funcoes, saida)
        if isinstance(alvo, (str, list)):
            if not isinstance(indice, int) or isinstance(indice, bool):
                raise ErroJogo("O índice deve ser um número inteiro.")
            try:
                return alvo[indice]
            except IndexError:
                raise ErroJogo("Índice fora do tamanho do texto ou da lista.")
        if isinstance(alvo, dict):
            try:
                return alvo[indice]
            except KeyError:
                raise ErroJogo(f"A chave '{indice}' não existe no dicionário.")
        raise ErroJogo("Acesso por colchetes não é permitido neste tipo de dado.")

    if isinstance(no, ast.Name):
        if no.id == "True":
            return True
        if no.id == "False":
            return False
        if no.id in env:
            return env[no.id]
        if no.id in funcoes:
            return funcoes[no.id]
        raise ErroJogo(f"O nome '{no.id}' ainda não existe. Confira como foi escrito.")

    if isinstance(no, ast.UnaryOp):
        v = avaliar(no.operand, env, funcoes, saida)
        if isinstance(no.op, ast.USub):
            if not valor_numerico(v):
                raise ErroJogo("Sinal negativo só funciona com números.")
            return _validar_numero(-v)
        if isinstance(no.op, ast.UAdd):
            if not valor_numerico(v):
                raise ErroJogo("Sinal positivo só funciona com números.")
            return _validar_numero(v)
        if isinstance(no.op, ast.Not):
            return not bool(v)
        raise ErroJogo("Operador não permitido nesta fase.")

    if isinstance(no, ast.BoolOp):
        if isinstance(no.op, ast.And):
            for item in no.values:
                if not bool(avaliar(item, env, funcoes, saida)):
                    return False
            return True
        if isinstance(no.op, ast.Or):
            for item in no.values:
                if bool(avaliar(item, env, funcoes, saida)):
                    return True
            return False
        raise ErroJogo("Operador lógico não permitido nesta fase.")

    if isinstance(no, ast.Compare):
        esq = avaliar(no.left, env, funcoes, saida)
        for op, comp in zip(no.ops, no.comparators):
            dire = avaliar(comp, env, funcoes, saida)
            if not _comparar(esq, op, dire):
                return False
            esq = dire
        return True

    if isinstance(no, ast.Call):
        if no.keywords:
            raise ErroJogo("Nesta fase, não use argumentos nomeados na chamada.")
        if isinstance(no.func, ast.Name):
            nome_fn = no.func.id
            args = [avaliar(a, env, funcoes, saida) for a in no.args]
            res_builtin = _chamar_funcao_builtin(nome_fn, args, env, funcoes, saida)
            if res_builtin is not None or nome_fn in ("range", "type", "int", "str", "len", "round", "abs", "max", "min"):
                return res_builtin
            fn_alvo = env.get(nome_fn) or funcoes.get(nome_fn)
            if isinstance(fn_alvo, _FuncaoUsuario):
                return _invocar_funcao_usuario(fn_alvo, args, env, funcoes, saida)
            raise ErroJogo(f"O comando ou função '{nome_fn}' não existe ou não está liberado.")

        if isinstance(no.func, ast.Attribute):
            receptor = avaliar(no.func.value, env, funcoes, saida)
            args = [avaliar(a, env, funcoes, saida) for a in no.args]
            return _chamar_metodo(receptor, no.func.attr, args)

        raise ErroJogo("Tipo de chamada não permitido nesta fase.")

    if isinstance(no, ast.BinOp):
        esq = avaliar(no.left, env, funcoes, saida)
        dire = avaliar(no.right, env, funcoes, saida)
        op = no.op
        if isinstance(op, ast.Add) and isinstance(esq, str) and isinstance(dire, str):
            resultado = esq + dire
            if len(resultado) > LIMITE_TEXTO:
                raise ErroJogo("O texto ficou longo demais para esta fase.")
            return resultado
        if isinstance(op, ast.Mult) and isinstance(esq, str) and isinstance(dire, int) and not isinstance(dire, bool):
            if dire > LIMITE_TEXTO:
                raise ErroJogo("Repetição grande demais para esta fase.")
            return esq * dire
        if valor_numerico(esq) and valor_numerico(dire):
            try:
                if isinstance(op, ast.Add):
                    resultado = esq + dire
                elif isinstance(op, ast.Sub):
                    resultado = esq - dire
                elif isinstance(op, ast.Mult):
                    resultado = esq * dire
                elif isinstance(op, ast.Div):
                    resultado = esq / dire
                elif isinstance(op, ast.FloorDiv):
                    resultado = esq // dire
                elif isinstance(op, ast.Mod):
                    resultado = esq % dire
                else:
                    raise ErroJogo("Esta operação ainda não está disponível. Use + - * / // ou %.")
            except ZeroDivisionError:
                raise ErroJogo("Não é possível dividir por zero.")
            return _validar_numero(resultado)
        raise ErroJogo("Não é possível misturar texto e número nesta conta.")

    raise ErroJogo("Este tipo de expressão ainda não é permitido nesta fase.")


def _executar_bloco(instrucoes, env, saida, funcoes):
    for instrucao in instrucoes:
        try:
            if (
                isinstance(instrucao, ast.Assign)
                and len(instrucao.targets) == 1
                and isinstance(instrucao.targets[0], ast.Name)
            ):
                env[instrucao.targets[0].id] = avaliar(instrucao.value, env, funcoes, saida)
            elif (
                isinstance(instrucao, ast.Assign)
                and len(instrucao.targets) == 1
                and isinstance(instrucao.targets[0], ast.Subscript)
            ):
                alvo_sub = instrucao.targets[0]
                colecao = avaliar(alvo_sub.value, env, funcoes, saida)
                chave = avaliar(alvo_sub.slice, env, funcoes, saida)
                valor = avaliar(instrucao.value, env, funcoes, saida)
                if isinstance(colecao, dict):
                    if not isinstance(chave, (str, int, float)) or isinstance(chave, bool):
                        raise ErroJogo("Use texto ou número como chave do dicionário.")
                    colecao[chave] = valor
                elif isinstance(colecao, list) and isinstance(chave, int) and not isinstance(chave, bool):
                    colecao[chave] = valor
                else:
                    raise ErroJogo("Atribuição por índice não permitida neste tipo.")
            elif isinstance(instrucao, ast.AugAssign) and isinstance(instrucao.target, ast.Name):
                nome_var = instrucao.target.id
                if nome_var not in env:
                    raise ErroJogo(f"A variável '{nome_var}' precisa existir antes de ser atualizada.")
                atual = env[nome_var]
                parcela = avaliar(instrucao.value, env, funcoes, saida)
                if isinstance(instrucao.op, ast.Add):
                    if isinstance(atual, str) and isinstance(parcela, str):
                        novo_txt = atual + parcela
                        if len(novo_txt) > LIMITE_TEXTO:
                            raise ErroJogo("O texto ficou longo demais para esta fase.")
                        env[nome_var] = novo_txt
                    elif valor_numerico(atual) and valor_numerico(parcela):
                        env[nome_var] = _validar_numero(atual + parcela)
                    else:
                        raise ErroJogo("Tipos incompatíveis ao somar na variável.")
                elif isinstance(instrucao.op, ast.Sub) and valor_numerico(atual) and valor_numerico(parcela):
                    env[nome_var] = _validar_numero(atual - parcela)
                else:
                    raise ErroJogo("Operação de atualização não permitida nesta fase.")
            elif (
                isinstance(instrucao, ast.Expr)
                and isinstance(instrucao.value, ast.Call)
                and isinstance(instrucao.value.func, ast.Name)
                and instrucao.value.func.id == "print"
            ):
                if instrucao.value.keywords:
                    raise ErroJogo("Nesta fase, o print não usa opções extras.")
                saida.append(" ".join(str(avaliar(a, env, funcoes, saida)) for a in instrucao.value.args))
            elif isinstance(instrucao, ast.If):
                if bool(avaliar(instrucao.test, env, funcoes, saida)):
                    _executar_bloco(instrucao.body, env, saida, funcoes)
                elif instrucao.orelse:
                    _executar_bloco(instrucao.orelse, env, saida, funcoes)
            elif isinstance(instrucao, ast.For):
                if not isinstance(instrucao.target, ast.Name):
                    raise ErroJogo("Use um nome simples após o for.")
                iteravel = avaliar(instrucao.iter, env, funcoes, saida)
                if not isinstance(iteravel, (list, tuple, str)):
                    raise ErroJogo("Use range(...) ou uma lista após o for.")
                if len(iteravel) > LIMITE_PASSOS_LOOP:
                    raise ErroJogo("A coleção ultrapassou o limite de repetições da fase.")
                passos = 0
                for item in iteravel:
                    passos += 1
                    if passos > LIMITE_PASSOS_LOOP:
                        raise ErroJogo("O laço ultrapassou o limite de repetições da fase.")
                    env[instrucao.target.id] = item
                    try:
                        _executar_bloco(instrucao.body, env, saida, funcoes)
                    except _ContinuarLaco:
                        continue
            elif isinstance(instrucao, ast.While):
                passos = 0
                while bool(avaliar(instrucao.test, env, funcoes, saida)):
                    passos += 1
                    if passos > LIMITE_PASSOS_LOOP:
                        raise ErroJogo("O laço while repetiu demais. Confira a condição de parada.")
                    try:
                        _executar_bloco(instrucao.body, env, saida, funcoes)
                    except _ContinuarLaco:
                        continue
            elif isinstance(instrucao, ast.Continue):
                raise _ContinuarLaco()
            elif isinstance(instrucao, ast.FunctionDef):
                if instrucao.args.vararg or instrucao.args.kwarg or instrucao.args.defaults:
                    raise ErroJogo("Nesta fase, use parâmetros simples na função: def nome(a, b):")
                params = [arg.arg for arg in instrucao.args.args]
                fn_obj = _FuncaoUsuario(params, instrucao.body)
                funcoes[instrucao.name] = fn_obj
                env[instrucao.name] = fn_obj
            elif isinstance(instrucao, ast.Expr) and isinstance(instrucao.value, ast.Call):
                avaliar(instrucao.value, env, funcoes, saida)
            elif isinstance(instrucao, ast.Return):
                val = avaliar(instrucao.value, env, funcoes, saida) if instrucao.value is not None else None
                raise _RetornoFuncao(val)
            else:
                raise ErroJogo("Instrução não permitida nesta fase.")
        except ErroJogo as erro:
            if erro.linha is None:
                erro.linha = instrucao.lineno
            raise


def executar(codigo, env_inicial):
    """Executa instruções seguras do jogo em AST e retorna (saida, env, arvore)."""
    try:
        arvore = ast.parse(codigo)
    except SyntaxError as erro:
        raise ErroJogo("Erro de escrita. Confira parênteses, aspas, dois-pontos e indentação.", erro.lineno)
    env, saida, funcoes = dict(env_inicial), [], {}
    try:
        _executar_bloco(arvore.body, env, saida, funcoes)
    except _RetornoFuncao:
        raise ErroJogo("Use return apenas dentro de uma função def.")
    except _ContinuarLaco:
        raise ErroJogo("Use continue apenas dentro de um laço for ou while.")
    return "\n".join(saida), env, arvore


# ---------- Conteúdo: introdução, trilha, álbum e fases ----------
INTRODUCAO = {
    "titulo": "Introdução: o que é programar?",
    "secoes": [
        {
            "titulo": "Programar",
            "paragrafos": [
                "Programar é escrever instruções claras para o computador executar, uma de cada vez, na ordem em que aparecem.",
                "O computador não adivinha o que você quer dizer. Ele faz exatamente o que está escrito, como uma receita: se faltar um passo ou houver um passo confuso, o resultado muda.",
            ],
        },
        {
            "titulo": "O que é Python",
            "paragrafos": [
                "Python é uma linguagem de programação, ou seja, um conjunto de palavras e regras que o computador entende.",
                "Muitas palavras do Python vêm do inglês. Sempre que surgir um termo novo, o significado e o uso prático serão explicados.",
            ],
        },
        {
            "titulo": "Onde o código é escrito e executado",
            "itens": [
                ["Editor", "É o espaço onde você escreve o código. Neste jogo, a caixa de código na lateral direita faz o papel de editor."],
                ["Terminal", "É uma janela de texto onde comandos são executados. Foi nela que este jogo foi iniciado."],
                ["Executar", "No terminal, o comando python seguido do nome do arquivo executa o programa de cima para baixo."],
            ],
        },
        {
            "titulo": "Cidades a cada 50 fases, figurinhas e lógica fase a fase",
            "itens": [
                ["Nova cidade a cada 50 fases", "A cada bloco de 50 fases (1–50, 51–100, 101–150... até 500), a cidade muda de identidade visual e cores."],
                ["Figurinha da cidade finalizada", "Ao concluir todas as 50 fases de um ciclo, você conquista a figurinha representando aquela cidade finalizada no álbum."],
                ["Conceito novo a cada fase", "Cada fase apresenta um novo passo ou conceito de lógica em Python para você construir e evoluir."],
                ["Reiniciar fase", "Recomeça apenas a fase atual e zera as dicas e histórico dela, mantendo as melhorias já conquistadas."],
                ["Reiniciar jogo", "Apaga todo o progresso guardado e volta o Setor Zero do início."],
            ],
        },
        {
            "titulo": "Como estudar",
            "paragrafos": [
                "Leia a mensagem de erro com calma, mude uma coisa de cada vez e tente novamente. Não existe limite de tentativas e errar faz parte do aprendizado.",
            ],
        },
    ],
}


def preencher(obj, valores):
    if isinstance(obj, str):
        for chave, valor in valores.items():
            obj = obj.replace("{" + chave + "}", str(valor))
        return obj
    if isinstance(obj, (list, tuple)):
        return [preencher(x, valores) for x in obj]
    if isinstance(obj, dict):
        return {k: preencher(v, valores) for k, v in obj.items()}
    return obj


def _buscar_fase_por_numero(numero_fase):
    for idx, f in enumerate(FASES):
        if f["numero"] == numero_fase:
            return idx, f
    return (-1, None)


def _estado_para_missao(estado, fase, pf):
    return {
        "energia": estado.get("energia", 0),
        "melhorias_totais": estado.get("melhorias_totais", 0),
        "nivel": estado.get("nivel", 1),
        "missoes_concluidas": pf.get("missoes_concluidas", 0),
    }


def dados_missao(estado):
    num_sel = estado.get("fase_selecionada", 1)
    _, fase = _buscar_fase_por_numero(num_sel)
    setor = _setor_da_fase(num_sel)
    if not fase:
        return {
            "fase_numero": num_sel,
            "fase_titulo": f"Fase {num_sel} (Em construção)",
            "conceito_logica": f"Novo conceito de lógica em Python — Fase {num_sel}",
            "setor": setor,
            "disponivel": False,
            "numero": 1,
            "total": 1,
            "objetivo": "Este módulo ainda está em preparação na expansão do Setor Zero.",
            "briefing": {
                "titulo": f"Fase {num_sel} — Expansão do Setor Zero",
                "secoes": [
                    {
                        "titulo": "Status da expansão",
                        "paragrafos": [
                            f"Esta fase pertence ao {setor['codigo']} ({setor['nome']}) e ainda não possui arquivo fase_{num_sel:02d}.py cadastrado na pasta fases/.",
                            "Você pode voltar para a trilha ou visitar o álbum de setores.",
                        ],
                    }
                ],
            },
        }

    f_num = fase["numero"]
    pf = estado["progresso_por_fase"].get(str(f_num), {"missoes_concluidas": 0, "energia": estado["energia"]})
    m_idx = pf["missoes_concluidas"]
    missoes = fase["missoes"]
    if m_idx >= len(missoes):
        return None
    m = missoes[m_idx]
    ctx = _estado_para_missao(estado, fase, pf)
    valores = {"energia": ctx["energia"]}
    secoes_base = m.get("secoes")
    if not secoes_base and isinstance(m.get("briefing"), dict):
        secoes_base = m["briefing"].get("secoes")
    secoes = list(secoes_base or [])
    regras_fase = m.get("regras_ast") or fase.get("regras_ast")
    if regras_fase:
        secoes.append(
            {
                "titulo": "Regras desta etapa (Avaliador AST)",
                "itens": regras_fase,
            }
        )
    return preencher(
        {
            "fase_numero": f_num,
            "fase_titulo": fase["titulo"],
            "conceito_logica": fase.get("conceito_logica"),
            "setor": setor,
            "disponivel": True,
            "numero": m_idx + 1,
            "total": len(missoes),
            "titulo": m["titulo"],
            "objetivo": m["objetivo"],
            "briefing": {
                "titulo": f"Fase {f_num} — Missão {m_idx + 1}: {m['titulo']}",
                "secoes": secoes,
            },
        },
        valores,
    )


def resumo_trilha(estado):
    fases_por_num = {f["numero"]: f for f in FASES}
    concluidas_set = set(estado.get("fases_concluidas", []))
    desbloq_limite = estado.get("fase_desbloqueada", 1)
    max_fase = SETORES[-1]["fase_fim"] if SETORES else max(len(FASES), META_FASES_INICIAL)

    itens = []
    for num in range(1, max_fase + 1):
        modulo = fases_por_num.get(num)
        setor = _setor_da_fase(num)
        concluida = num in concluidas_set
        desbloqueada = num <= desbloq_limite or concluida
        titulo = modulo["titulo"] if modulo else f"Desafio {num} — Nova lógica em Python"
        conceito = modulo["conceito_logica"] if modulo else f"Conceito novo de lógica em Python (#{num})"
        boas_vindas = modulo["boas_vindas_aria"] if modulo else f"Etapa {num} em {setor['nome']} — {conceito}."
        itens.append({
            "numero": num,
            "titulo": titulo,
            "conceito_logica": conceito,
            "setor_numero": setor["numero"],
            "setor_codigo": setor["codigo"],
            "setor_nome": setor["nome"],
            "tem_modulo": modulo is not None,
            "boas_vindas_aria": boas_vindas,
            "desbloqueada": desbloqueada,
            "concluida": concluida,
            "selecionada": num == estado.get("fase_selecionada", 1),
        })
    return itens


def resumo_album(estado):
    concluidas_set = set(estado.get("fases_concluidas", []))
    cartas = []
    for setor in SETORES:
        fases_setor = list(range(setor["fase_inicio"], setor["fase_fim"] + 1))
        feitas_no_setor = sum(1 for n in fases_setor if n in concluidas_set)
        faltam = max(0, len(fases_setor) - feitas_no_setor)
        desbloqueada = feitas_no_setor >= len(fases_setor)
        cartas.append({
            **setor,
            "fases_concluidas_setor": feitas_no_setor,
            "fases_faltando": faltam,
            "desbloqueada": desbloqueada,
            "status": "CIDADE FINALIZADA" if desbloqueada else "EM ANDAMENTO",
        })
    return {
        "total_setores": len(cartas),
        "desbloqueadas_qtd": sum(1 for c in cartas if c["desbloqueada"]),
        "cartas": cartas,
        "celebracao_pendente": estado.get("celebracao_pendente"),
    }


def resposta_estado(estado, **extra):
    fase_ref = estado.get("fase_selecionada", 1)
    ciclo_atual = _setor_da_fase(fase_ref)
    historico_fase_atual = estado.get("historico_por_fase", {}).get(str(fase_ref), [])
    return {
        "estado": estado,
        "ciclo_atual": ciclo_atual,
        "missao": dados_missao(estado),
        "historico_fase": historico_fase_atual,
        "trilha": resumo_trilha(estado),
        "album": resumo_album(estado),
        "total_fases_carregadas": len(FASES),
        "total_fases_planejadas": SETORES[-1]["fase_fim"] if SETORES else META_FASES_INICIAL,
        **extra,
    }


def enviar_codigo(codigo):
    estado = carregar()
    _, fase = _buscar_fase_por_numero(estado["fase_selecionada"])
    if not fase:
        return resposta_estado(estado, ok=False, mensagem="Esta fase ainda não está disponível para execução.")

    f_num = fase["numero"]
    chave_pf = str(f_num)
    pf = estado["progresso_por_fase"].setdefault(chave_pf, {"missoes_concluidas": 0, "energia": estado["energia"]})
    m_idx = pf["missoes_concluidas"]
    missoes = fase["missoes"]

    if m_idx >= len(missoes):
        return resposta_estado(estado, ok=True, mensagem=f"Todas as missões da Fase {f_num} já foram concluídas.")

    chave_dica = f"{f_num}:{m_idx}"
    if TENTATIVAS["chave"] != chave_dica:
        TENTATIVAS.update(chave=chave_dica, quantidade=0)

    missao = missoes[m_idx]
    ctx = _estado_para_missao(estado, fase, pf)
    ini = missao["inicial"](ctx)
    saida, linha = "", None
    try:
        saida, env, arvore = executar(codigo, ini)
        motivo = missao["verificar"](arvore, saida, env, ini)
    except ErroJogo as erro:
        motivo, linha = str(erro), erro.linha

    agora_str = datetime.now().strftime("%H:%M:%S")

    if motivo is None:
        energia_calculada = missao["energia_final"](env, ini, saida)
        if isinstance(energia_calculada, bool) or not isinstance(energia_calculada, (int, float)):
            energia_nova = estado["energia"] + 20
        else:
            energia_nova = max(0, int(energia_calculada))

        msg_sucesso = preencher(missao["sucesso"], {"energia": energia_nova})
        _registrar_historico_fase(estado, f_num, {
            "horario": agora_str,
            "missao_numero": m_idx + 1,
            "missao_titulo": missao["titulo"],
            "codigo": codigo,
            "saida": saida,
            "ok": True,
            "mensagem": msg_sucesso,
            "dica": "",
            "linha": None,
        })

        pf["missoes_concluidas"] = m_idx + 1
        pf["energia"] = energia_nova
        estado["energia"] = energia_nova
        estado["melhorias_totais"] = int(estado.get("melhorias_totais", 0)) + 1

        fase_agora_concluida = pf["missoes_concluidas"] >= len(missoes)
        prox_num = None
        nova_carta = None

        if fase_agora_concluida:
            if f_num not in estado["fases_concluidas"]:
                estado["fases_concluidas"].append(f_num)
                estado["fases_concluidas"] = sorted(set(estado["fases_concluidas"]))

            max_fase_planejada = SETORES[-1]["fase_fim"] if SETORES else META_FASES_INICIAL
            prox_candidato = _proximo_numero_fase(f_num)
            if prox_candidato is None and f_num + 1 <= max_fase_planejada:
                prox_candidato = f_num + 1

            if prox_candidato is not None:
                prox_num = prox_candidato
                estado["fase_desbloqueada"] = max(estado["fase_desbloqueada"], prox_num)
                estado["progresso_por_fase"].setdefault(
                    str(prox_num), {"missoes_concluidas": 0, "energia": energia_nova}
                )
                estado["fase_selecionada"] = prox_num

            setor = _setor_da_fase(f_num)
            if setor and f_num == setor["fase_fim"]:
                fases_setor = set(range(setor["fase_inicio"], setor["fase_fim"] + 1))
                if fases_setor.issubset(set(estado["fases_concluidas"])):
                    if setor["numero"] not in estado.get("cartas_desbloqueadas", []):
                        cartas = set(estado.get("cartas_desbloqueadas", []))
                        cartas.add(setor["numero"])
                        estado["cartas_desbloqueadas"] = sorted(cartas)
                    nova_carta = setor
                    estado["celebracao_pendente"] = {
                        "setor_numero": setor["numero"],
                        "codigo": setor["codigo"],
                        "nome": setor["nome"],
                        "mensagem": (
                            f"Parabéns! Você finalizou as fases {setor['fase_inicio']}–{setor['fase_fim']} "
                            f"e conquistou a figurinha da {setor['nome']} finalizada no Álbum!"
                        ),
                    }

        total_mc = 0
        for f in FASES:
            num_item = f["numero"]
            item_pf = estado["progresso_por_fase"].get(str(num_item), {"missoes_concluidas": 0})
            if num_item in estado["fases_concluidas"]:
                total_mc += len(f["missoes"])
            elif num_item == estado["fase_selecionada"]:
                total_mc += item_pf["missoes_concluidas"]
        estado["missoes_concluidas"] = max(estado["missoes_concluidas"], total_mc)

        _normalizar_estado(estado)
        salvar(estado)
        TENTATIVAS.update(chave=f"{f_num}:{pf['missoes_concluidas']}", quantidade=0)
        return resposta_estado(
            estado,
            ok=True,
            saida=saida,
            fase_concluida=fase_agora_concluida,
            fase_concluida_numero=f_num if fase_agora_concluida else None,
            proxima_fase_numero=prox_num if fase_agora_concluida else None,
            carta_conquistada=nova_carta,
            ir_para_album=nova_carta is not None,
            mensagem=msg_sucesso,
        )

    dicas = missao["dicas"]
    numero = min(TENTATIVAS["quantidade"] + 1, len(dicas))
    TENTATIVAS["quantidade"] += 1
    dica_texto = f"Dica {numero} de {len(dicas)}: {dicas[numero - 1]}"
    _registrar_historico_fase(estado, f_num, {
        "horario": agora_str,
        "missao_numero": m_idx + 1,
        "missao_titulo": missao["titulo"],
        "codigo": codigo,
        "saida": saida,
        "ok": False,
        "mensagem": motivo,
        "dica": dica_texto,
        "linha": linha,
    })
    _normalizar_estado(estado)
    salvar(estado)
    return resposta_estado(
        estado,
        ok=False,
        saida=saida,
        mensagem=motivo,
        linha=linha,
        dica=dica_texto,
    )


def selecionar_fase(num_fase):
    estado = carregar()
    desbloqueadas = {item["numero"] for item in resumo_trilha(estado) if item["desbloqueada"]}
    if num_fase not in desbloqueadas:
        return None
    estado["fase_selecionada"] = num_fase
    estado["progresso_por_fase"].setdefault(str(num_fase), {"missoes_concluidas": 0, "energia": estado["energia"]})
    salvar(estado)
    TENTATIVAS.update(chave="", quantidade=0)
    return resposta_estado(estado, ok=True, mensagem=f"Fase {num_fase} selecionada na trilha.")


def reiniciar_fase_atual():
    estado = carregar()
    f_num = estado["fase_selecionada"]
    estado["progresso_por_fase"][str(f_num)] = {"missoes_concluidas": 0, "energia": estado["energia"]}
    estado.setdefault("historico_por_fase", {})[str(f_num)] = []
    if f_num in estado["fases_concluidas"]:
        estado["fases_concluidas"] = [x for x in estado["fases_concluidas"] if x != f_num]
    salvar(estado)
    TENTATIVAS.update(chave="", quantidade=0)
    return resposta_estado(estado, ok=True, mensagem=f"Fase {f_num} reiniciada. As melhorias e outras fases foram mantidas.")


def reiniciar_jogo_inteiro():
    manter_intro = carregar().get("introducao_vista", False)
    estado = novo_estado()
    estado["introducao_vista"] = manter_intro
    salvar(estado)
    TENTATIVAS.update(chave="", quantidade=0)
    return resposta_estado(estado, ok=True, mensagem="Todo o progresso do jogo foi reiniciado.")


def limpar_celebracao():
    estado = carregar()
    estado["celebracao_pendente"] = None
    salvar(estado)
    return resposta_estado(estado, ok=True)


# ---------- Servidor HTTP com rotas separadas ----------
def _ler_arquivo_html(caminho_html, titulo_padrao, mensagem_padrao):
    if caminho_html.exists():
        return caminho_html.read_text(encoding="utf-8")
    return (
        "<!DOCTYPE html><html lang='pt-BR'><head><meta charset='utf-8'>"
        f"<title>Setor Zero — {titulo_padrao}</title></head>"
        "<body style='background:#07060f;color:#f2f0ff;font-family:sans-serif;padding:24px'>"
        f"<h2>Setor Zero — {titulo_padrao}</h2><p>{mensagem_padrao}</p>"
        "<p><a href='/trilha' style='color:#19f0ff'>Ir para Trilha</a> | "
        "<a href='/fase' style='color:#5dff9b'>Ir para Fase</a> | "
        "<a href='/album' style='color:#ff8ae8'>Ir para Álbum</a></p>"
        "</body></html>"
    )


class Manipulador(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        return

    def _enviar_json(self, status, payload):
        corpo = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def _enviar_html(self, html_texto):
        corpo = html_texto.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def _ler_json(self):
        tamanho = int(self.headers.get("Content-Length", "0") or "0")
        if tamanho < 0 or tamanho > LIMITE_CORPO:
            raise ValueError("Requisição grande demais.")
        bruto = self.rfile.read(tamanho) if tamanho else b"{}"
        return json.loads(bruto.decode("utf-8"))

    def do_GET(self):
        caminho = self.path.split("?", 1)[0]
        if caminho in ("/", "/trilha", "/trilha.html"):
            self._enviar_html(
                _ler_arquivo_html(ARQUIVO_TRILHA, "Trilha", "Crie trilha.html na pasta do projeto.")
            )
            return
        if caminho in ("/fase", "/fase.html"):
            self._enviar_html(
                _ler_arquivo_html(ARQUIVO_FASE, "Fase", "Crie fase.html na pasta do projeto.")
            )
            return
        if caminho in ("/album", "/album.html"):
            self._enviar_html(
                _ler_arquivo_html(ARQUIVO_ALBUM, "Álbum", "Crie album.html na pasta do projeto.")
            )
            return
        if caminho == "/index.html" and ARQUIVO_INDEX_LEGADO.exists():
            self._enviar_html(ARQUIVO_INDEX_LEGADO.read_text(encoding="utf-8"))
            return
        if caminho == "/api/estado":
            with TRAVA:
                estado = carregar()
                self._enviar_json(200, resposta_estado(estado, introducao=INTRODUCAO))
            return
        self._enviar_json(404, {"erro": "Rota não encontrada."})

    def do_POST(self):
        caminho = self.path.split("?", 1)[0]
        try:
            corpo = self._ler_json()
        except (ValueError, json.JSONDecodeError, UnicodeDecodeError) as erro:
            self._enviar_json(400, {"erro": str(erro)})
            return

        with TRAVA:
            if caminho == "/api/enviar":
                codigo = corpo.get("codigo", "")
                if not isinstance(codigo, str):
                    self._enviar_json(400, {"erro": "Código inválido."})
                    return
                if len(codigo) > LIMITE_CODIGO:
                    self._enviar_json(400, {"erro": f"Código muito longo (máximo de {LIMITE_CODIGO} caracteres)."})
                    return
                self._enviar_json(200, enviar_codigo(codigo))
                return

            if caminho == "/api/selecionar_fase":
                num_fase = corpo.get("fase")
                if isinstance(num_fase, bool) or not isinstance(num_fase, int):
                    self._enviar_json(400, {"erro": "Número de fase inválido."})
                    return
                res = selecionar_fase(num_fase)
                if res is None:
                    self._enviar_json(403, {"erro": "Fase ainda bloqueada."})
                    return
                self._enviar_json(200, res)
                return

            if caminho == "/api/introducao":
                estado = carregar()
                estado["introducao_vista"] = True
                salvar(estado)
                self._enviar_json(200, resposta_estado(estado, ok=True))
                return

            if caminho == "/api/reiniciar_fase":
                self._enviar_json(200, reiniciar_fase_atual())
                return

            if caminho == "/api/reiniciar_jogo":
                self._enviar_json(200, reiniciar_jogo_inteiro())
                return

            if caminho == "/api/limpar_celebracao":
                self._enviar_json(200, limpar_celebracao())
                return

        self._enviar_json(404, {"erro": "Rota não encontrada."})


def rodar():
    servidor = ThreadingHTTPServer((HOST, PORTA), Manipulador)
    print(
        f"Setor Zero rodando em http://localhost:{PORTA} "
        f"({len(FASES)} fases carregadas | {len(SETORES)} cidades/setores / {SETORES[-1]['fase_fim']} fases planejadas)"
    )
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
    finally:
        servidor.server_close()


if __name__ == "__main__":
    rodar()