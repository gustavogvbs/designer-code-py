# Designer Code - Python API

API REST desenvolvida em Python utilizando Flask, responsável por executar diferentes operações matemáticas e processamentos numéricos.

O projeto foi desenvolvido com foco em organização de código, separação de responsabilidades e boas práticas de arquitetura, utilizando conceitos como **Programação Orientada a Objetos (POO), Factory Pattern, abstração e injeção de dependências**.

## 🚀 Tecnologias

- **Python** — Linguagem principal.
- **Flask** — Framework para construção da API REST.
- **NumPy** — Biblioteca para operações matemáticas e computação numérica.
- **Pytest** — Framework para execução de testes automatizados.

## 📁 Estrutura do projeto

```text
designer-code-py/
│
├── src/
│   ├── calculators/
│   │   ├── calculator_1.py
│   │   ├── calculator_2.py
│   │   └── calculator_3.py
│   │
│   ├── drivers/
│   │   ├── interfaces/
│   │   └── numpy_handler.py
│   │
│   ├── errors/
│   │   ├── error_controller.py
│   │   ├── http_bad_request.py
│   │   └── http_unprocessable_entity.py
│   │
│   └── main/
│       ├── factories/
│       ├── routes/
│       └── server/
│
├── requirements.txt
└── run.py
```

## ⚙️ Funcionalidades

A API disponibiliza três calculadoras, cada uma responsável por um processamento específico.

### Calculator 1

Recebe um número e executa uma sequência de operações matemáticas, dividindo o valor inicial em três partes e combinando os resultados de diferentes expressões.

**Endpoint:**

`POST /calculator/1`

**Request:**

```json
{
  "number": 10
}
```

**Response:**

```json
{
  "data": {
    "Calculator": 1,
    "result": 0.00
  }
}
```

### Calculator 2

Recebe uma lista de números, aplica uma transformação matemática em cada elemento e utiliza o NumPy para calcular o desvio padrão dos valores transformados.

**Endpoint:**

`POST /calculator/2`

**Request:**

```json
{
  "numbers": [10, 20, 30, 40, 50]
}
```

**Response:**

```json
{
  "data": {
    "Calculator": 2,
    "result": 0.00
  }
}
```

### Calculator 3

Recebe uma lista de números e realiza dois processamentos:

- Calcula a variância utilizando NumPy.
- Calcula a multiplicação de todos os elementos da lista.

Em seguida, verifica se a variância é maior ou igual ao resultado da multiplicação. Caso a condição não seja atendida, a API retorna um erro HTTP 400.

**Endpoint:**

`POST /calculator/3`

**Request:**

```json
{
  "numbers": [1, 2, 3, 4, 5]
}
```

**Response:**

```json
{
  "data": {
    "Calculator": 3,
    "result": 2.00,
    "Success": true
  }
}
```

*Os valores apresentados nas respostas são ilustrativos.*

## 🏗️ Arquitetura

O projeto utiliza uma estrutura modular, buscando manter cada responsabilidade isolada.

### Calculators

Contém as classes responsáveis pelas regras de negócio e pelos cálculos realizados pela aplicação.

### Factories

Responsáveis pela instanciação das calculadoras e pela injeção de suas dependências.

### Drivers

Contém as implementações responsáveis pela comunicação com bibliotecas externas, como o NumPy.

A utilização de interfaces permite desacoplar as regras de negócio das implementações específicas.

### Routes

Responsáveis por disponibilizar os endpoints HTTP e encaminhar as requisições para suas respectivas calculadoras.

### Errors

Centraliza o tratamento de exceções e a padronização das respostas de erro da API.

## 🛠️ Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/gustavogvbs/designer-code-py.git
```

### 2. Acesse a pasta

```bash
cd designer-code-py
```

### 3. Crie um ambiente virtual

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Execute a aplicação

```bash
python run.py
```

A API estará disponível em:

```text
http://localhost:3000
```

## 🧪 Testes

O projeto utiliza Pytest como ferramenta para execução de testes automatizados.

Para executar os testes, utilize:

```bash
pytest
```

## 🎯 Objetivos do projeto

- Aplicar conceitos de Programação Orientada a Objetos.
- Desenvolver APIs REST utilizando Flask.
- Trabalhar com separação de responsabilidades.
- Aplicar padrões de projeto, como Factory Pattern.
- Utilizar abstrações e injeção de dependências.
- Trabalhar com bibliotecas de processamento numérico.
- Implementar tratamento e padronização de erros.

---

**Desenvolvido por [Gustavo Vilas Boas](https://github.com/gustavogvbs).**
