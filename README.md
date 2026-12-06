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

O programa executa instruções da Linguagem L suportando os três comandos básicos:
- `V <- V + 1` (incremento)
- `V <- V - 1` (decremento)
- `IF V != 0 GOTO L` (desvio condicional)

Gerencia variáveis de entrada (`X1, X2, ...`), variáveis locais (`Z1, Z2, ...`) e saída (`Y`), além de permitir a visualização passo a passo do estado das variáveis a cada instrução executada (os snapshots).

## Requisitos

- Python 3.8 ou superior

## Como Executar

**Execução padrão** (passando os valores das variáveis de entrada `X1, X2, ...`):
```bash
python3 main.py [arquivo_programa.l] 10 100 7 8
