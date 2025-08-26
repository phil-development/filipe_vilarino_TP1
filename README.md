# 📋 Task Manager CLI

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Clean Code](https://img.shields.io/badge/Clean%20Code-Principles-green)]()
[![Status](https://img.shields.io/badge/Project-Academic-lightgrey)]()

Sistema de **gestão de tarefas** desenvolvido como parte da disciplina **Projeto de Bloco: Fundamentos de Dados [25E3_5]** do **Instituto Infnet**, pelo aluno **Filipe Vasconcelos Vilarino**.

---

## 🎯 Objetivo

O projeto consiste em uma **aplicação de linha de comando (CLI)** para gerenciar tarefas, aplicando conceitos de:

- Estruturas de dados (`listas`, `enum`, `dataclass`)
- Manipulação de datas
- Laços de repetição (`while`, `for`)
- Funções e modularização
- Boas práticas de **Clean Code**

---

## ✨ Funcionalidades

- ➕ **Adicionar Tarefa**  
- 📄 **Listar Tarefas** (todas ou pendentes)  
- ✅ **Marcar como Concluída**  
- 🗑️ **Remover Tarefa**  
- 📆 **Prazo Final (opcional)**  
- 🚨 **Níveis de Urgência** (LOW / MEDIUM / HIGH)  
- 🔄 **Validações Interativas**  
  - ID inexistente → opção de tentar novamente ou voltar ao menu  
  - Data inválida → opção de corrigir ou deixar em branco  

---

## 🏗️ Estrutura do Projeto

```
filipe_vilarino_TP1/
└── src/
    ├── main.py                 # Ponto de entrada
    ├── models/                 # Entidades (Task, Enums)
    │   └── task.py
    ├── repositories/           # Persistência (in-memory)
    │   └── task_repository.py
    ├── services/               # Regras de negócio
    │   └── task_service.py
    ├── cli/                    # Interface de linha de comando
    │   ├── menu.py
    │   └── prompts.py
    └── utils/                  # Funções utilitárias
        ├── datetime_utils.py
        ├── io_utils.py
        └── printing.py
```

---

## ▶️ Como Executar

### 1. Clonar o repositório
```bash
git clone https://github.com/phil-development/task-manager-cli.git
cd task-manager-cli
```

### 2. Acessar a pasta raiz do projeto
```bash
cd filipe_vilarino_TP1
```

### 3. Executar com Python (3.10+)
```bash
python -m src.main
```

---

## 🖥️ Exemplo de Uso

```text
========================
      TASK MANAGER      
========================
1) Adicionar tarefa
2) Listar tarefas
3) Marcar tarefa como concluída
4) Remover tarefa
5) Sair
========================
Escolha uma opção: 1

Descrição da tarefa: Estudar SQL
Prazo final (dd/mm/aaaa) — opcional: 30/08/2025
Urgência [L]ow / [M]edium / [H]igh (padrão M): H

✅ Tarefa criada (ID 1).

Lista completa de tarefas:
+----+----------------+---------------------+------------+----------+-----------+
| ID | Descrição      | Criada em           | Prazo      | Urgência | Status    |
+====+================+=====================+============+==========+===========+
| 1  | Estudar SQL    | 25/08/2025 20:45:12 | 30/08/2025 | HIGH     | Pendente |
+----+----------------+---------------------+------------+----------+-----------+
```

---

## 📚 Tecnologias Utilizadas

- [Python 3.10+](https://www.python.org/)
- `dataclasses`  
- `enum`  
- Estrutura modular em múltiplos pacotes (`models`, `repositories`, `services`, `cli`, `utils`)

---

## 👨‍🎓 Autor

**Filipe Vasconcelos Vilarino**  
📍 Aluno de Engenharia de Software – Instituto Infnet  
📅 Projeto da disciplina **Projeto de Bloco: Fundamentos de Dados [25E3_5]**  
🔗 GitHub: [phil-development](https://github.com/phil-development)  
🔗 LinkedIn: [Filipe Vilarino](https://www.linkedin.com/in/filipe-vilarino-a53286283/)

---

## 📜 Licença

Este projeto foi desenvolvido para fins **acadêmicos** no Instituto Infnet.  
O uso é livre para fins de estudo e aprendizado.
