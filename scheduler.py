from abc import ABC, abstractmethod
from typing import List, Optional
from process import Process, ProcessState
import time

class Scheduler(ABC):
    """Abstract base class for all scheduling algorithms"""
    
    def __init__(self, processes: List[Process]):
        """
        Initialize scheduler with a list of processes.
        
        Args:
            processes (List[Process]): List of processes to schedule
        """
        self.processes = processes
        self.execution_order = []
        self.current_time = 0
        self.total_wait_time = 0
        self.total_turnaround_time = 0
    
    @abstractmethod
    def schedule(self) -> List[str]:
        """
        Execute the scheduling algorithm.
        
        Returns:
            List[str]: List of execution steps for display
        """
        pass
    
    def get_ready_processes(self) -> List[Process]:
        """Get all processes in ready state"""
        return [p for p in self.processes if p.is_ready()]
    
    def get_running_processes(self) -> List[Process]:
        """Get all processes in running state"""
        return [p for p in self.processes if p.is_running()]
    
    def all_processes_finished(self) -> bool:
        """Check if all processes are finished"""
        return all(p.is_finished() or p.is_blocked() for p in self.processes)
    
    def execute_process(self, process: Process, time_slice: int = 1) -> str:
        """
        Execute a process for given time slice.
        
        Args:
            process (Process): Process to execute
            time_slice (int): Time slice to execute
            
        Returns:
            str: Execution message
        """
        process.set_running()
        finished = process.execute(time_slice)
        
        if finished:
            process.completion_time = self.current_time + 1
            process.turnaround_time = process.completion_time - process.creation_time
            message = f"-> Executando {process.name} (PID {process.pid}) - CPU restante: {process.cpu_time}\n✓ Processo {process.pid} finalizado!"
        else:
            message = f"-> Executando {process.name} (PID {process.pid}) - CPU restante: {process.cpu_time}"
        
        self.current_time += time_slice
        return message
    
    def calculate_statistics(self):
        """Calculate waiting and turnaround time statistics"""
        finished_processes = [p for p in self.processes if p.is_finished()]
        if finished_processes:
            self.total_wait_time = sum(p.wait_time for p in finished_processes)
            self.total_turnaround_time = sum(p.turnaround_time for p in finished_processes)


class FIFOScheduler(Scheduler):
    """First In First Out (FIFO) scheduler"""
    
    def schedule(self) -> List[str]:
        """Execute FIFO scheduling algorithm"""
        execution_log = ["Executando por FIFO (First In First Out)..."]
        
        # Sort by PID (creation order)
        ready_processes = sorted(self.get_ready_processes(), key=lambda x: x.pid)
        
        for process in ready_processes:
            if not process.is_finished():
                while not process.is_finished():
                    message = self.execute_process(process)
                    execution_log.append(message)
                    time.sleep(0.5)  # Visual delay
        
        self.calculate_statistics()
        return execution_log


class SJFScheduler(Scheduler):
    """Shortest Job First (SJF) scheduler"""
    
    def schedule(self) -> List[str]:
        """Execute SJF scheduling algorithm"""
        execution_log = ["Executando por SJF (Shortest Job First)..."]
        
        while not self.all_processes_finished():
            ready_processes = self.get_ready_processes()
            if not ready_processes:
                break
            
            # Sort by remaining CPU time (shortest first)
            ready_processes.sort(key=lambda x: x.cpu_time)
            shortest_process = ready_processes[0]
            
            # Execute the shortest process completely
            while not shortest_process.is_finished():
                message = self.execute_process(shortest_process)
                execution_log.append(message)
                time.sleep(0.5)  # Visual delay
        
        self.calculate_statistics()
        return execution_log


class RoundRobinScheduler(Scheduler):
    """Round Robin scheduler with quantum = 2"""
    
    def __init__(self, processes: List[Process], quantum: int = 2):
        """
        Initialize Round Robin scheduler.
        
        Args:
            processes (List[Process]): List of processes
            quantum (int): Time quantum (default 2)
        """
        super().__init__(processes)
        self.quantum = quantum
        self.ready_queue = []
    
    def schedule(self) -> List[str]:
        """Execute Round Robin scheduling algorithm"""
        execution_log = [f"Executando por Round Robin (quantum = {self.quantum})..."]
        
        # Initialize ready queue with all ready processes
        self.ready_queue = [p for p in self.processes if p.is_ready()]
        
        while self.ready_queue:
            current_process = self.ready_queue.pop(0)  # Get first process from queue
            
            if current_process.is_finished():
                continue
            
            # Execute for quantum time or until finished
            time_executed = 0
            while time_executed < self.quantum and not current_process.is_finished():
                message = self.execute_process(current_process, 1)
                execution_log.append(message)
                time_executed += 1
                time.sleep(0.5)  # Visual delay
            
            # If process is not finished, put it back at the end of the queue
            if not current_process.is_finished():
                current_process.set_ready()
                self.ready_queue.append(current_process)
                execution_log.append(f"   Processo {current_process.pid} retorna ao final da fila (quantum esgotado)")
        
        self.calculate_statistics()
        return execution_log


class PriorityScheduler(Scheduler):
    """Priority-based scheduler (1 = highest priority)"""
    
    def schedule(self) -> List[str]:
        """Execute Priority scheduling algorithm"""
        execution_log = ["Executando por Prioridade (1 = mais alta)..."]
        
        while not self.all_processes_finished():
            ready_processes = self.get_ready_processes()
            if not ready_processes:
                break
            
            # Sort by priority (1 is highest, then by PID for tie-breaking)
            ready_processes.sort(key=lambda x: (x.priority, x.pid))
            highest_priority_process = ready_processes[0]
            
            # Execute the highest priority process completely
            while not highest_priority_process.is_finished():
                message = self.execute_process(highest_priority_process)
                execution_log.append(message)
                time.sleep(0.5)  # Visual delay
        
        self.calculate_statistics()
        return execution_log


class SchedulerFactory:
    """Factory class to create appropriate scheduler instances"""
    
    @staticmethod
    def create_scheduler(algorithm: str, processes: List[Process]) -> Optional[Scheduler]:
        """
        Create a scheduler instance based on algorithm name.
        
        Args:
            algorithm (str): Algorithm name ('fifo', 'sjf', 'rr', 'prio')
            processes (List[Process]): List of processes to schedule
            
        Returns:
            Optional[Scheduler]: Scheduler instance or None if invalid algorithm
        """
        algorithm = algorithm.lower().strip()
        
        if algorithm == 'fifo':
            return FIFOScheduler(processes)
        elif algorithm == 'sjf':
            return SJFScheduler(processes)
        elif algorithm == 'rr':
            return RoundRobinScheduler(processes)
        elif algorithm == 'prio':
            return PriorityScheduler(processes)
        else:
            return None
    
    @staticmethod
    def get_available_algorithms() -> List[str]:
        """Get list of available scheduling algorithms"""
        return ['fifo', 'sjf', 'rr', 'prio']
    
    @staticmethod
    def get_algorithm_description(algorithm: str) -> str:
        """Get description of scheduling algorithm"""
        descriptions = {
            'fifo': 'First In First Out - Executa processos na ordem de criação',
            'sjf': 'Shortest Job First - Executa processo com menor tempo de CPU primeiro',
            'rr': 'Round Robin - Executa processos em fatias de tempo (quantum = 2)',
            'prio': 'Priority - Executa processo com maior prioridade primeiro (1 = mais alta)'
        }
        return descriptions.get(algorithm.lower(), 'Algoritmo desconhecido')