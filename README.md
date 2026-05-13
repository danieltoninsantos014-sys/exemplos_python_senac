# 🏫 Projeto Escola

Este é um projeto simples desenvolvido em Python com o objetivo de praticar:

- Entrada de dados com `input()`
- Estruturas condicionais (`if` e `else`)
- Manipulação de texto com `.lower()`
- Uso do módulo `os`

O programa pergunta ao usuário se há aula no período da tarde e responde de acordo com a resposta informada.

---

# 📁 Estrutura do Projeto

```bash
.
├── escola.py
└── README.md
```

---

# 📜 Código do Projeto

Arquivo: `escola.py`

```python
import os
os.system('cls')

resposta = input("Tem aula de tarde? (s/n): ")

if resposta.lower() == "s":
    print("Estou fora")
if resposta.lower() == "n":
    print("Estou dentro")
else:
    print('resposta invalida')
```

---

# ⚙️ Funcionamento do Programa

Quando o programa é executado, ele:

1. Limpa o terminal usando:

```python
os.system('cls')
```

2. Faz a pergunta:

```python
Tem aula de tarde? (s/n):
```

3. Analisa a resposta digitada pelo usuário.

---

# 🧠 Lógica do Código

## Caso o usuário responda:

### ✅ `s`

O programa exibe:

```python
Estou fora
```

### ✅ `n`

O programa exibe:

```python
Estou dentro
```

### ❌ Qualquer outro valor

O programa exibe:

```python
resposta invalida
```

---

# 💻 Tecnologias Utilizadas

- Python 3
- Biblioteca padrão `os`

---

# ▶️ Como Executar o Projeto

## 1️⃣ Instalar o Python

Baixe o Python no site oficial:

https://www.python.org/

---

## 2️⃣ Clonar o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
```

---

## 3️⃣ Entrar na pasta do projeto

```bash
cd seu-repositorio
```

---

## 4️⃣ Executar o arquivo

```bash
python escola.py
```

---

# 📌 Exemplo de Execução

```bash
Tem aula de tarde? (s/n): s
Estou fora
```

---

# 🔍 Explicação do `.lower()`

O método:

```python
resposta.lower()
```

serve para transformar letras maiúsculas em minúsculas.

Exemplo:

```python
"S".lower()
```

Resultado:

```python
"s"
```

Isso permite que o usuário digite tanto `S` quanto `s`.

---

# ⚠️ Observação Importante

No código atual existe um pequeno detalhe na lógica:

```python
if resposta.lower() == "s":
```

e depois:

```python
if resposta.lower() == "n":
```

O ideal seria utilizar `elif` para evitar comportamentos inesperados.

Exemplo melhorado:

```python
if resposta.lower() == "s":
    print("Estou fora")

elif resposta.lower() == "n":
    print("Estou dentro")

else:
    print("resposta invalida")
```

---

# 🚀 Possíveis Melhorias Futuras

- Adicionar interface gráfica
- Melhorar validação de respostas
- Permitir múltiplas perguntas
- Criar menu interativo
- Compatibilidade com Linux e MacOS

---

# 👨‍💻 Autor

## Daniel dos Santos Tonin

Projeto desenvolvido para estudos e prática de programação em Python.
