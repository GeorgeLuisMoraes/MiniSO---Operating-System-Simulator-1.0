from typing import List, Dict, Optional
import random
import sys
from process import Process, ProcessState
from scheduler import SchedulerFactory

class OSSimulator:
    """
    Classe principal do simulador do Sistema Operacional que gerencia processos e executa comandos.
    """
    
    def __init__(self):
        self.processes: List[Process] = []
        self.process_counter = 1
        self.running = True
        self.commands = {
            'create': self.create_process,
            'list': self.list_processes,
            'run': self.run_scheduler,
            'block': self.block_process,
            'unblock': self.unblock_process,
            'kill': self.kill_process,
            'help': self.show_help,
            'clear': self.clear_screen,
            'status': self.show_status,
            'exit': self.exit_simulator
        }
        
        print("🖥️  MiniSO - Operating System Simulator")
        print("=" * 50)
        print("Sistema Operacional iniciado com sucesso!")
        print("Digite 'help' para ver os comandos disponíveis.\n")
    
    def create_process(self, args: List[str]) -> str:
        """
        Cria um novo processo com atributos aleatórios.
        
        Args:
            args (List[str]): Argumentos do comando [nome]
            
        Returns:
            str: Mensagem de resultado
        """
        if len(args) < 1:
            return "❌ Erro: Especifique o nome do processo. Uso: create <nome>"
        
        name = args[0]
        
        # Check if process name already exists
        if any(p.name == name for p in self.processes):
            return f"❌ Erro: Processo '{name}' já existe!"
        
        # Criar processo com atributos aleatórios
        process = Process(name)
        process.creation_time = len(self.processes)  # Criação simples baseada na contagem de processos
        self.processes.append(process)
        
        return (f"✅ Processo criado: {name} (PID {process.pid})\n"
                f"   CPU: {process.cpu_time}, Memória: {process.memory}MB, "
                f"Prioridade: {process.priority}")
    
    def list_processes(self, args: List[str]) -> str:
        """
        Lista todos os processos e seus estados atuais.
        
        Args:
            args (List[str]): Argumentos do comando (não utilizados)
            
        Returns:
            str: Lista de processos formatada
        """
        if not self.processes:
            return "📋 Nenhum processo encontrado. Use 'create <nome>' para criar um processo."
        
        result = ["\n📋 Lista de Processos:"]
        result.append(Process.get_table_header())
        result.append(Process.get_table_separator())
        
        for process in self.processes:
            result.append(str(process))
        
        # Adiciona estatísticas resumidas
        total_processes = len(self.processes)
        ready_count = len([p for p in self.processes if p.is_ready()])
        running_count = len([p for p in self.processes if p.is_running()])
        blocked_count = len([p for p in self.processes if p.is_blocked()])
        finished_count = len([p for p in self.processes if p.is_finished()])
        
        result.append(Process.get_table_separator())
        result.append(f"Total: {total_processes} | Prontos: {ready_count} | "
                     f"Executando: {running_count} | Bloqueados: {blocked_count} | "
                     f"Finalizados: {finished_count}")
        
        return "\n".join(result)
    
    def run_scheduler(self, args: List[str]) -> str:
        if len(args) < 1:
            algorithms = SchedulerFactory.get_available_algorithms()
            return (f"❌ Erro: Especifique o algoritmo. Disponíveis: {', '.join(algorithms)}\n"
                   f"Uso: run <algoritmo>")
        
        algorithm = args[0].lower()
        
        # Check if there are processes to schedule
        ready_processes = [p for p in self.processes if p.is_ready()]
        if not ready_processes:
            return "❌ Nenhum processo pronto para execução. Crie processos ou desbloqueie processos existentes."
        
        # Create scheduler
        scheduler = SchedulerFactory.create_scheduler(algorithm, self.processes.copy())
        if not scheduler:
            algorithms = SchedulerFactory.get_available_algorithms()
            return f"❌ Algoritmo '{algorithm}' não encontrado. Disponíveis: {', '.join(algorithms)}"
        
        # Show algorithm description
        description = SchedulerFactory.get_algorithm_description(algorithm)
        result = [f"\n🚀 {description}", "=" * 60]
        
        try:
            # Execute scheduling
            execution_log = scheduler.schedule()
            result.extend(execution_log)
            
            # Update original processes with results
            for i, original_process in enumerate(self.processes):
                for scheduled_process in scheduler.processes:
                    if original_process.pid == scheduled_process.pid:
                        self.processes[i] = scheduled_process
                        break
            
            result.append("=" * 60)
            result.append("✅ Execução concluída!")
            
        except Exception as e:
            result.append(f"❌ Erro durante execução: {str(e)}")
        
        return "\n".join(result)
    
    def block_process(self, args: List[str]) -> str:
        """
        Block a process by PID.
        
        Args:
            args (List[str]): Command arguments [PID]
            
        Returns:
            str: Result message
        """
        if len(args) < 1:
            return "❌ Erro: Especifique o PID do processo. Uso: block <PID>"
        
        try:
            pid = int(args[0])
        except ValueError:
            return "❌ Erro: PID deve ser um número."
        
        process = self.find_process_by_pid(pid)
        if not process:
            return f"❌ Processo com PID {pid} não encontrado."
        
        if process.is_finished():
            return f"❌ Processo {pid} já está finalizado e não pode ser bloqueado."
        
        if process.is_blocked():
            return f"⚠️  Processo {pid} ({process.name}) já está bloqueado."
        
        process.block()
        return f"🔒 Processo {pid} ({process.name}) foi bloqueado."
    
    def unblock_process(self, args: List[str]) -> str:
        """
        Unblock a process by PID.
        
        Args:
            args (List[str]): Command arguments [PID]
            
        Returns:
            str: Result message
        """
        if len(args) < 1:
            return "❌ Erro: Especifique o PID do processo. Uso: unblock <PID>"
        
        try:
            pid = int(args[0])
        except ValueError:
            return "❌ Erro: PID deve ser um número."
        
        process = self.find_process_by_pid(pid)
        if not process:
            return f"❌ Processo com PID {pid} não encontrado."
        
        if not process.is_blocked():
            return f"⚠️  Processo {pid} ({process.name}) não está bloqueado."
        
        process.unblock()
        return f"🔓 Processo {pid} ({process.name}) foi desbloqueado."
    
    def kill_process(self, args: List[str]) -> str:
        """
        Terminate a process by PID.
        
        Args:
            args (List[str]): Command arguments [PID]
            
        Returns:
            str: Result message
        """
        if len(args) < 1:
            return "❌ Erro: Especifique o PID do processo. Uso: kill <PID>"
        
        try:
            pid = int(args[0])
        except ValueError:
            return "❌ Erro: PID deve ser um número."
        
        process = self.find_process_by_pid(pid)
        if not process:
            return f"❌ Processo com PID {pid} não encontrado."
        
        if process.is_finished():
            return f"⚠️  Processo {pid} ({process.name}) já está finalizado."
        
        process.kill()
        return f"💀 Processo {pid} ({process.name}) foi terminado."
    
    def show_help(self, args: List[str]) -> str:
        """Show available commands and their usage"""
        help_text = [
            "\n📖 Comandos Disponíveis:",
            "=" * 50,
            "create <nome>     - Criar um novo processo",
            "list             - Listar todos os processos",
            "run <algoritmo>  - Executar escalonamento",
            "                   Algoritmos: fifo, sjf, rr, prio",
            "block <PID>      - Bloquear um processo",
            "unblock <PID>    - Desbloquear um processo", 
            "kill <PID>       - Terminar um processo",
            "status           - Mostrar estatísticas do sistema",
            "clear            - Limpar a tela",
            "help             - Mostrar esta ajuda",
            "exit             - Sair do simulador",
            "=" * 50,
            "\n📚 Algoritmos de Escalonamento:"
        ]
        
        algorithms = SchedulerFactory.get_available_algorithms()
        for algo in algorithms:
            description = SchedulerFactory.get_algorithm_description(algo)
            help_text.append(f"  {algo:<6} - {description}")
        
        return "\n".join(help_text)
    
    def show_status(self, args: List[str]) -> str:
        """Show system status and statistics"""
        if not self.processes:
            return "📊 Sistema vazio - nenhum processo criado."
        
        total = len(self.processes)
        ready = len([p for p in self.processes if p.is_ready()])
        running = len([p for p in self.processes if p.is_running()])
        blocked = len([p for p in self.processes if p.is_blocked()])
        finished = len([p for p in self.processes if p.is_finished()])
        
        total_memory = sum(p.memory for p in self.processes)
        avg_priority = sum(p.priority for p in self.processes) / total
        total_cpu_remaining = sum(p.cpu_time for p in self.processes if not p.is_finished())
        
        status = [
            "\n📊 Status do Sistema:",
            "=" * 40,
            f"Total de Processos: {total}",
            f"  • Prontos:        {ready}",
            f"  • Executando:     {running}",
            f"  • Bloqueados:     {blocked}",
            f"  • Finalizados:    {finished}",
            "",
            f"Memória Total:      {total_memory} MB",
            f"Prioridade Média:   {avg_priority:.1f}",
            f"CPU Restante:       {total_cpu_remaining} unidades",
            "=" * 40
        ]
        
        return "\n".join(status)
    
    def clear_screen(self, args: List[str]) -> str:
        """Clear the screen"""
        import os
        os.system('cls' if os.name == 'nt' else 'clear')
        return "🖥️  MiniSO - Operating System Simulator\n" + "=" * 50
    
    def exit_simulator(self, args: List[str]) -> str:
        """Exit the simulator"""
        self.running = False
        return "👋 Encerrando o simulador. Até logo!"
    
    def find_process_by_pid(self, pid: int) -> Optional[Process]:
        """
        Find a process by its PID.
        
        Args:
            pid (int): Process ID to search for
            
        Returns:
            Optional[Process]: Process if found, None otherwise
        """
        for process in self.processes:
            if process.pid == pid:
                return process
        return None
    
    def parse_command(self, user_input: str) -> tuple:
        """
        Parse user input into command and arguments.
        
        Args:
            user_input (str): Raw user input
            
        Returns:
            tuple: (command, arguments_list)
        """
        parts = user_input.strip().split()
        if not parts:
            return "", []
        
        command = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []
        return command, args
    
    def execute_command(self, command: str, args: List[str]) -> str:
        """
        Execute a command with given arguments.
        
        Args:
            command (str): Command to execute
            args (List[str]): Command arguments
            
        Returns:
            str: Command result message
        """
        if command in self.commands:
            try:
                return self.commands[command](args)
            except Exception as e:
                return f"❌ Erro ao executar comando '{command}': {str(e)}"
        else:
            return f"❌ Comando '{command}' não reconhecido. Digite 'help' para ver os comandos disponíveis."
    
    def run(self):
        """Main execution loop"""
        while self.running:
            try:
                user_input = input("SO> ").strip()
                
                if not user_input:
                    continue
                
                command, args = self.parse_command(user_input)
                result = self.execute_command(command, args)
                
                if result:
                    print(result)
                    
            except KeyboardInterrupt:
                print("\n\n⚠️  Interrupção detectada. Digite 'exit' para sair ou continue usando o simulador.")
            except EOFError:
                print("\n👋 Encerrando o simulador...")
                break
            except Exception as e:
                print(f"❌ Erro inesperado: {str(e)}")
        
        print("Sistema finalizado com sucesso!")


if __name__ == "__main__":
    # This allows the module to be run directly for testing
    simulator = OSSimulator()
    simulator.run()