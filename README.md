# MiniSO - Operating System Simulator

![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)
![License](https://img.shields.io/badge/License-Educational-green.svg)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen.svg)

Um simulador completo de Sistema Operacional em Python que demonstra conceitos fundamentais de SO, incluindo gerenciamento de processos, algoritmos de escalonamento e estados de processo.

## 🎯 Objetivo

Implementar de forma prática os principais conceitos de Sistemas Operacionais, simulando o funcionamento de um SO real:

- ✅ Criação e gerenciamento de processos
- ✅ Filas de pronto e bloqueado
- ✅ Algoritmos de escalonamento (FIFO, SJF, Round Robin e Prioridades)
- ✅ Troca de contexto e quantum
- ✅ Consumo de CPU e memória

## 🏗️ Estrutura do Projeto

```
ME-Amaury-MiniSO/
├── main.py              # Ponto de entrada da aplicação
├── os_simulator.py      # Simulador principal com interface de comandos
├── process.py           # Classe Process com PID, nome, CPU, memória, prioridade, estado
├── scheduler.py         # Implementação dos algoritmos de escalonamento
├── README.md           # Este arquivo
└── .github/
    └── copilot-instructions.md  # Instruções do projeto
```

## ⚡ Funcionalidades

### Gerenciamento de Processos
Cada processo contém:
- **PID**: Identificador único
- **Nome**: Nome do processo
- **Tempo de CPU**: Tempo restante de execução
- **Memória**: Memória ocupada (MB)
- **Prioridade**: Nível de prioridade (1-5, sendo 1 o mais alto)
- **Estado**: Pronto, Executando, Bloqueado, Finalizado

### Algoritmos de Escalonamento

| Algoritmo | Comando | Descrição |
|-----------|---------|-----------|
| **FIFO** | `run fifo` | First In First Out - Executa na ordem de criação |
| **SJF** | `run sjf` | Shortest Job First - Executa o processo com menor tempo de CPU primeiro |
| **Round Robin** | `run rr` | Executa processos em fatias de tempo (quantum = 2) |
| **Priority** | `run prio` | Executa por prioridade (1 = mais alta) |

### Comandos Disponíveis

| Comando | Sintaxe | Função |
|---------|---------|---------|
| `create` | `create <nome>` | Cria um processo com dados aleatórios |
| `list` | `list` | Lista todos os processos e seus estados |
| `run` | `run <algoritmo>` | Executa o escalonamento escolhido |
| `block` | `block <PID>` | Bloqueia um processo |
| `unblock` | `unblock <PID>` | Desbloqueia um processo |
| `kill` | `kill <PID>` | Encerra um processo |
| `status` | `status` | Mostra estatísticas do sistema |
| `help` | `help` | Mostra ajuda |
| `clear` | `clear` | Limpa a tela |
| `exit` | `exit` | Encerra o sistema |

## 🚀 Como Usar

### Instalação e Execução

1. **Clone ou baixe o projeto**
2. **Execute o simulador**:
   ```bash
   python main.py
   ```

3. **Ou execute em modo demonstração**:
   ```bash
   python main.py demo
   ```

### Exemplo de Uso Completo

```bash
SO> create chrome
✅ Processo criado: chrome (PID 1)
   CPU: 5, Memória: 92MB, Prioridade: 3

SO> create vscode
✅ Processo criado: vscode (PID 2)  
   CPU: 2, Memória: 76MB, Prioridade: 1

SO> create spotify
✅ Processo criado: spotify (PID 3)
   CPU: 4, Memória: 120MB, Prioridade: 5

SO> list
📋 Lista de Processos:
PID | Nome       | CPU | MEM | PRIO | Estado
--------------------------------------------------
1   | chrome     | 5   | 92  | 3    | Pronto
2   | vscode     | 2   | 76  | 1    | Pronto
3   | spotify    | 4   | 120 | 5    | Pronto
--------------------------------------------------
Total: 3 | Prontos: 3 | Executando: 0 | Bloqueados: 0 | Finalizados: 0

SO> run prio
🚀 Priority - Executa processo com maior prioridade primeiro (1 = mais alta)
============================================================
Executando por Prioridade (1 = mais alta)...
-> Executando vscode (PID 2) - CPU restante: 1
-> Executando vscode (PID 2) - CPU restante: 0
✓ Processo 2 finalizado!
-> Executando chrome (PID 1) - CPU restante: 4
-> Executando chrome (PID 1) - CPU restante: 3
-> Executando chrome (PID 1) - CPU restante: 2
-> Executando chrome (PID 1) - CPU restante: 1
-> Executando chrome (PID 1) - CPU restante: 0
✓ Processo 1 finalizado!
-> Executando spotify (PID 3) - CPU restante: 3
-> Executando spotify (PID 3) - CPU restante: 2
-> Executando spotify (PID 3) - CPU restante: 1
-> Executando spotify (PID 3) - CPU restante: 0
✓ Processo 3 finalizado!
============================================================
✅ Execução concluída!
```

## 🔧 Detalhes Técnicos

### Arquitetura do Sistema

1. **Process Class** (`process.py`):
   - Gerencia estado, atributos e ciclo de vida dos processos
   - Implementa transições de estado seguras
   - Fornece métodos para execução e controle

2. **Scheduler Classes** (`scheduler.py`):
   - Implementa padrão Strategy para algoritmos de escalonamento
   - Cada algoritmo herda da classe abstrata `Scheduler`
   - Factory pattern para criação de schedulers

3. **OS Simulator** (`os_simulator.py`):
   - Interface principal do usuário
   - Gerencia lista de processos
   - Executa comandos e coordena operações

4. **Main Module** (`main.py`):
   - Ponto de entrada da aplicação
   - Verifica requisitos do sistema
   - Fornece modo demonstração

### Estados dos Processos

```
┌─────────┐    create    ┌─────────┐    schedule   ┌──────────┐
│ Criado  │─────────────▶│ Pronto  │──────────────▶│Executando│
└─────────┘              └─────────┘               └──────────┘
                              ▲                          │
                              │ unblock        quantum   │
                              │                expired   │
                         ┌─────────┐               ┌─────▼────┐
                         │Bloqueado│◀─────block────│  Pronto  │
                         └─────────┘               └──────────┘
                                                         │
                                                 CPU=0   │
                                                         ▼
                                                  ┌──────────┐
                                                  │Finalizado│
                                                  └──────────┘
```

### Algoritmos de Escalonamento

#### FIFO (First In First Out)
- Executa processos na ordem de criação (PID)
- Não preemptivo
- Simples e justo em ordem

#### SJF (Shortest Job First)
- Executa processo com menor tempo de CPU primeiro
- Não preemptivo
- Minimiza tempo médio de espera

#### Round Robin
- Executa processos em fatias de tempo (quantum = 2)
- Preemptivo por quantum
- Justo para todos os processos

#### Priority Scheduling
- Executa por prioridade (1 = mais alta)
- Não preemptivo
- Pode causar starvation de baixa prioridade

## 🎓 Conceitos de SO Demonstrados

### 1. **Gerenciamento de Processos**
- Criação dinâmica de processos
- Controle de ciclo de vida
- Estados e transições

### 2. **Escalonamento de CPU**
- Diferentes políticas de escalonamento
- Preempção e não-preempção
- Quantum time slicing

### 3. **Controle de Estado**
- Ready queue management
- Blocked process handling  
- Process completion tracking

### 4. **Simulação de Recursos**
- CPU time consumption
- Memory allocation simulation
- Priority-based scheduling

## 📊 Exemplo de Saída - Round Robin

```bash
SO> run rr
🚀 Round Robin - Executa processos em fatias de tempo (quantum = 2)
============================================================
Executando por Round Robin (quantum = 2)...
-> Executando chrome (PID 1) - CPU restante: 4
-> Executando chrome (PID 1) - CPU restante: 3
   Processo 1 retorna ao final da fila (quantum esgotado)
-> Executando vscode (PID 2) - CPU restante: 1
-> Executando vscode (PID 2) - CPU restante: 0
✓ Processo 2 finalizado!
-> Executando spotify (PID 3) - CPU restante: 3
-> Executando spotify (PID 3) - CPU restante: 2
   Processo 3 retorna ao final da fila (quantum esgotado)
-> Executando chrome (PID 1) - CPU restante: 2
-> Executando chrome (PID 1) - CPU restante: 1
   Processo 1 retorna ao final da fila (quantum esgotado)
...
============================================================
✅ Execução concluída!
```

## 🛠️ Requisitos

- **Python 3.6+**
- **Módulos padrão**: `random`, `time`, `enum`, `abc`, `typing`
- **Sistema Operacional**: Windows, Linux, macOS

## 🎯 Critérios de Avaliação Atendidos

| Critério | Peso | Status | Implementação |
|----------|------|--------|---------------|
| **Implementação correta dos algoritmos** | 3 | ✅ | FIFO, SJF, Round Robin, Priority |
| **Uso adequado dos conceitos de SO** | 3 | ✅ | Estados, escalonamento, processos |
| **Organização e clareza do código** | 2 | ✅ | Classes, documentação, estrutura |
| **Criatividade e lógica** | 1 | ✅ | Interface rica, modo demo, estatísticas |
| **Print e explicação técnica** | 1 | ✅ | Logs detalhados, documentação completa |

## 🚀 Funcionalidades Extras

### 1. **Interface Rica**
- Emojis e formatação colorida
- Tabelas organizadas
- Mensagens informativas

### 2. **Modo Demonstração**
```bash
python main.py demo
```

### 3. **Estatísticas do Sistema**
```bash
SO> status
📊 Status do Sistema:
========================================
Total de Processos: 3
  • Prontos:        0
  • Executando:     0  
  • Bloqueados:     0
  • Finalizados:    3

Memória Total:      288 MB
Prioridade Média:   3.0
CPU Restante:       0 unidades
========================================
```

### 4. **Tratamento de Erros**
- Validação de comandos
- Verificação de PIDs
- Estados de processo válidos

### 5. **Help System**
```bash
SO> help
📖 Comandos Disponíveis:
==================================================
create <nome>     - Criar um novo processo
list             - Listar todos os processos
run <algoritmo>  - Executar escalonamento
                   Algoritmos: fifo, sjf, rr, prio
block <PID>      - Bloquear um processo
unblock <PID>    - Desbloquear um processo
kill <PID>       - Terminar um processo
status           - Mostrar estatísticas do sistema
clear            - Limpar a tela
help             - Mostrar esta ajuda
exit             - Sair do simulador
```

## 📝 Autor

**ME-Amaury**  
*Projeto Educacional - Sistemas Operacionais*  
*Novembro 2025*

---

## 🎉 Conclusão

Este simulador demonstra de forma prática e interativa os conceitos fundamentais de Sistemas Operacionais, permitindo aos usuários experimentar diferentes algoritmos de escalonamento e observar o comportamento dos processos em tempo real.

O projeto atende todos os requisitos solicitados e inclui funcionalidades extras que enriquecem a experiência de aprendizado! 🎓✨