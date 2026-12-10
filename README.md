# Interpretador da Linguagem L — Teoria da Computação

Implementação em Python de um interpretador para a **Linguagem L**, desenvolvido para a disciplina de Teoria da Computação.

## 🎥 Vídeo Demonstrativo

* **Link do vídeo:** `[link do vídeo aqui]`

## Equipe

* **Integrantes da equipe (máx. 3):**
  * `Carlos Daniel Rodrigues de Oliveira - 566429`
  * `Paulo Josué de Almeida Teixeira Barros - 567608`
  * `Rafael Paiva de Lima - 570024`



## Sobre o Projeto

O programa executa instruções da Linguagem L suportando os quatro comandos básicos:
- `V <- V + 1` (incremento)
- `V <- V - 1` (decremento)
- `IF V != 0 GOTO L` (desvio condicional)
- `V <- V` (identidade: não altera o valor)

Gerencia variáveis de entrada (`X1, X2, ...`), variáveis locais (`Z1, Z2, ...`) e saída (`Y`), além de permitir a visualização passo a passo do estado das variáveis a cada instrução executada (os snapshots).

## Requisitos

- Python 3.8 ou superior

## Como Executar

**Execução padrão** (passando os valores das variáveis de entrada `X1, X2, ...`):
```bash
python3 main.py [arquivo_programa.l] 10 100 7 8
```

Substitua `[arquivo_programa.l]` pelo caminho real, sem os colchetes.
No Windows, use `python` em vez de `python3`, conforme sua instalação.
Não há dependências externas: o projeto utiliza apenas a biblioteca padrão.

### Integração com os módulos da equipe

A pasta deve conter `main.py`, `parser.py` e `interpretador.py`.
Nesta entrega da interface, os módulos dos colegas ainda precisam ser adicionados
em seus arquivos originais. Sem eles, a ajuda funciona, mas a execução informa
qual módulo está ausente. Os testes de integração são ignorados enquanto algum
dos dois arquivos estiver ausente; isso **não** significa integração aprovada.

- Parser: `parse_arquivo(caminho)` retorna `(instrucoes, tabela_rotulos)`.
- Instruções: dicionários com `label`, `op`, `var` e `target`.
- Núcleo: `executar(instrucoes, tabela_rotulos, entradas, ao_executar_passo=None)`
  retorna o inteiro final de `Y`.
- A CLI repassa as instruções diretamente: o parser e o núcleo corrigido
  utilizam a mesma chave `target` nos desvios, sem adaptação para `destino`.
- O callback recebe o próximo PC em base 0 e uma cópia da memória após cada
  instrução. Nenhum dos módulos dos colegas precisa ser alterado pela CLI.

O trecho do parser recebido por mensagem contém aparentes perdas de escapes
e indentação. A integração deve ser validada com o arquivo original do colega,
não com uma transcrição corrigida silenciosamente.

### Exemplos

Execute na pasta do projeto:

```bash
python main.py programas/soma.l 3 4
python main.py programas/multiplicacao.l 3 4
python main.py programas/sucessor.l 7
```

As saídas esperadas são, respectivamente, `7`, `12` e `8`, cada uma em sua
própria execução. O modo padrão imprime somente o resultado final, sem legenda.
As entradas são inteiros não negativos, atribuídos na ordem a `X1`, `X2`, etc.
É permitido executar sem entradas; variáveis não inicializadas são lidas como zero.
As variáveis auxiliares e a saída começam em zero em cada execução.

| Programa | Função | Observação |
| --- | --- | --- |
| [soma.l](programas/soma.l) | `Y = X1 + X2` | Consome X1 e X2 |
| [multiplicacao.l](programas/multiplicacao.l) | `Y = X1 * X2` | Consome X1; restaura X2 após cada soma |
| [sucessor.l](programas/sucessor.l) | `Y = X1 + 1` | Terceiro programa externo; consome X1 |

Os exemplos usam somente os quatro comandos primitivos: não usam atribuição
entre variáveis nem `GOTO` incondicional. Quando necessário, uma variável
auxiliar com valor 1 permite um desvio condicional sempre tomado. O rótulo `E`
não é definido nos exemplos, permitindo a parada por desvio para rótulo ausente.

### Modo passo a passo

```bash
python main.py -v programas/sucessor.l 0
```

Saída esperada após a integração:

```text
(2, [X1=0, Y=0])
(3, [X1=0, Y=1])
(8, [X1=0, Y=1])
Resultado final Y: 1
```

Cada snapshot mostra o estado **após** uma instrução e a posição da **próxima**
instrução em base 1. A posição `n + 1` representa o estado terminal. Não há
snapshot inicial adicional. São exibidas as variáveis presentes no dicionário
enviado pelo núcleo, ordenadas por nome; variáveis implícitas podem não aparecer.

### Ajuda e erros

```bash
python main.py --help
```

Argumentos inválidos (incluindo negativos, decimais e texto nas entradas) geram
mensagem em stderr e código de saída 2, sem iniciar a execução.
Erros de arquivo, codificação UTF-8, sintaxe e valores reportados pelo núcleo
geram mensagem em stderr e código de saída 1. Sucesso retorna código 0.

Um programa em L pode não terminar. A CLI não impõe um limite de passos;
interrompa manualmente com Ctrl+C se necessário. O timeout dos testes serve
apenas para impedir que uma regressão bloqueie a suíte, não é regra da linguagem.

## Testes

```bash
python -m unittest discover -s tests -v
```

A suíte em [test_programas.py](tests/test_programas.py) verifica argumentos,
saída padrão, erros e o contrato do callback com módulos simulados.
Quando os dois módulos reais estiverem presentes, também executa subprocessos
com soma, multiplicação, sucessor, programa externo, identidade, decremento no
zero, erro de sintaxe e snapshots reais. Os casos incluem entradas com zero
e resultados conhecidos. Execute novamente após adicionar os módulos dos colegas.

## Organização

- [main.py](main.py): argumentos, integração, mensagens e snapshots.
- [programas/](programas/): exemplos externos da Linguagem L.
- [tests/test_programas.py](tests/test_programas.py): testes da interface e integração.
- `parser.py`: responsabilidade do Integrante 1.
- `interpretador.py`: responsabilidade do Integrante 2.
