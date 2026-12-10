import re

_VARIAVEL = r"(?:X[1-9][0-9]*|Z[1-9][0-9]*|Y)"
_ROTULO = r"[A-Za-z][A-Za-z0-9_]*"
_PREFIXO_ROTULADO = re.compile(rf"^\[({_ROTULO})\]\s*(.*)$")
_PADROES_COMANDO = (
    ("INCR", re.compile(rf"^({_VARIAVEL})\s*(?:<-|←)\s*({_VARIAVEL})\s*\+\s*1$")),
    ("DECR", re.compile(rf"^({_VARIAVEL})\s*(?:<-|←)\s*({_VARIAVEL})\s*-\s*1$")),
    ("NOP", re.compile(rf"^({_VARIAVEL})\s*(?:<-|←|=)\s*({_VARIAVEL})$")),
    ("GOTO", re.compile(rf"^IF\s+({_VARIAVEL})\s*!=\s*0\s+GOTO\s+({_ROTULO})$", re.IGNORECASE)),
)

def _analisar_comando(codigo):
    """Retorna (opcode, variável, destino) ou None se a linha for inválida."""
    for op, padrao in _PADROES_COMANDO:
        resultado = padrao.fullmatch(codigo)
        if resultado:
            primeiro, segundo = resultado.groups()
            if op in ("INCR", "DECR", "NOP"):
                if primeiro != segundo:
                    return None
                return op, primeiro, None
            return op, primeiro, segundo
    return None
