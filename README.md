# Interpretador da Linguagem L

Interpretador em Python para programas escritos na Linguagem L, desenvolvido para a disciplina de Teoria da Computação. O projeto separa a análise do programa (`parser.py`), a execução (`interpretador.py`) e a interface de terminal (`main.py`).

## Requisitos

- Python 3.8 ou superior

## Equipe

- Carlos Daniel Rodrigues de Oliveira — 566429
- Paulo Josué de Almeida Teixeira Barros — 567608
- Rafael Paiva de Lima — 570024

## Vídeo demonstrativo

**link do drive**: `https://drive.google.com/file/d/14k04DxzciZiFSMMg3JiyedZMqNttw-T1/view?usp=sharing`

## Como executar

A forma geral é:

```bash
python3 main.py [-v] arquivo.l [X1 X2 ...]
```

Cada valor fornecido depois do arquivo inicializa uma entrada, em ordem: o primeiro valor vai para `X1`, o segundo para `X2` e assim por diante. As entradas devem ser inteiros não negativos.

Execução normal, que imprime somente o valor final de `Y`:

```bash
python3 main.py testes/soma.l 3 4
```

Execução detalhada, com snapshots após cada instrução:

```bash
python3 main.py -v testes/soma.l 3 4
```

Para ver as opções disponíveis:

```bash
python3 main.py --help
```

## Comandos reconhecidos

- `V <- V + 1` ou `V ← V + 1`: incrementa `V`.
- `V <- V - 1` ou `V ← V - 1`: decrementa `V`, mantendo o valor em zero se já for zero.
- `IF V != 0 GOTO L`: desvia para o rótulo `L` quando `V` não é zero.
- `V <- V`, `V ← V` ou `V = V`: instrução identidade (`NOP`), sem alteração na memória.

As variáveis aceitas são `Y`, `X1`, `X2`, ... e `Z1`, `Z2`, ... . `Y` começa em zero; variáveis locais não inicializadas também começam em zero. Rótulos são escritos entre colchetes antes de uma instrução, por exemplo `[LOOP]`, e comentários começam com `#`.

## Exemplos para os testes

Os arquivos `.l` em `testes/` são programas de exemplo executáveis. Rode cada comando a partir da raiz do projeto:

| Programa | Comando | Resultado esperado |
| --- | --- | --- |
| Soma de 3 e 4 | `python3 main.py testes/soma.l 3 4` | `7` |
| Multiplicação de 3 por 4 | `python3 main.py testes/multiplicacao.l 3 4` | `12` |
| Subtração de 3 de 7 | `python3 main.py testes/subtracao.l 7 3` | `4` |
| Subtração saturada (7 de 3) | `python3 main.py testes/subtracao.l 3 7` | `0` |
| Verificação de zero com entrada zero | `python3 main.py testes/zero.l 0` | `1` |
| Verificação de zero com entrada positiva | `python3 main.py testes/zero.l 5` | `0` |

## Estrutura do projeto

```text
.
├── main.py
├── parser.py
├── interpretador.py
├── testes/
│   ├── multiplicacao.l
│   ├── subtracao.l
│   ├── soma.l
│   └── zero.l
└── README.md
```
