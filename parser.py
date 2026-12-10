import re

_VARIAVEL = r"(?:X[1-9][0-9]*|Z[1-9][0-9]*|Y)"
_ROTULO = r"[A-Za-z][A-Za-z0-9_]*"
_PREFIXO_ROTULADO = re.compile(rf"^\[({_ROTULO})\]\s*(.*)$")
