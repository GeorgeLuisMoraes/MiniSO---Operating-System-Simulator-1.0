import random
from enum import Enum

class ProcessState(Enum):
    """Enumeration for process states"""
    READY = "Pronto"
    RUNNING = "Executando"
    BLOCKED = "Bloqueado"
    FINISHED = "Finalizado"

class Process:
    """
    Represents a process in the operating system simulator.
    
    Attributes:
        pid (int): Process identifier (unique)
        name (str): Process name
        cpu_time (int): Remaining CPU time needed
        original_cpu_time (int): Original CPU time (for display purposes)
        memory (int): Memory occupied by the process
        priority (int): Process priority (1-5, where 1 is highest)
        state (ProcessState): Current process state
        wait_time (int): Time spent waiting in ready queue
        turnaround_time (int): Total time from creation to completion
    """
    
    _pid_counter = 1  # Class variable to generate unique PIDs
    
    def __init__(self, name: str, cpu_time: int = None, memory: int = None, priority: int = None):
        """
        Initialize a new process with given or random attributes.
        
        Args:
            name (str): Process name
            cpu_time (int, optional): CPU time needed. Random 1-10 if not provided
            memory (int, optional): Memory usage. Random 50-200 if not provided
            priority (int, optional): Priority level. Random 1-5 if not provided
        """
        self.pid = Process._pid_counter
        Process._pid_counter += 1
        
        self.name = name
        self.cpu_time = cpu_time if cpu_time is not None else random.randint(1, 10)
        self.original_cpu_time = self.cpu_time
        self.memory = memory if memory is not None else random.randint(50, 200)
        self.priority = priority if priority is not None else random.randint(1, 5)
        self.state = ProcessState.READY
        
        # Statistics
        self.wait_time = 0
        self.turnaround_time = 0
        self.creation_time = 0
        self.completion_time = 0
    
    def execute(self, time_slice: int = 1) -> bool:
        """
        Execute the process for a given time slice.
        
        Args:
            time_slice (int): Amount of CPU time to consume
            
        Returns:
            bool: True if process is finished, False otherwise
        """
        if self.state != ProcessState.RUNNING:
            return False
        
        # Consume CPU time
        self.cpu_time = max(0, self.cpu_time - time_slice)
        
        # Check if process is finished
        if self.cpu_time == 0:
            self.state = ProcessState.FINISHED
            return True
        
        return False
    
    def block(self):
        """Block the process (move to blocked state)"""
        if self.state == ProcessState.READY or self.state == ProcessState.RUNNING:
            self.state = ProcessState.BLOCKED
    
    def unblock(self):
        """Unblock the process (move to ready state)"""
        if self.state == ProcessState.BLOCKED:
            self.state = ProcessState.READY
    
    def kill(self):
        """Terminate the process"""
        self.state = ProcessState.FINISHED
        self.cpu_time = 0
    
    def set_running(self):
        """Set process state to running"""
        if self.state == ProcessState.READY:
            self.state = ProcessState.RUNNING
    
    def set_ready(self):
        """Set process state to ready"""
        if self.state == ProcessState.RUNNING:
            self.state = ProcessState.READY
    
    def is_finished(self) -> bool:
        """Check if process is finished"""
        return self.state == ProcessState.FINISHED or self.cpu_time == 0
    
    def is_ready(self) -> bool:
        """Check if process is ready to run"""
        return self.state == ProcessState.READY
    
    def is_blocked(self) -> bool:
        """Check if process is blocked"""
        return self.state == ProcessState.BLOCKED
    
    def is_running(self) -> bool:
        """Check if process is currently running"""
        return self.state == ProcessState.RUNNING
    
    def get_remaining_time(self) -> int:
        """Get remaining CPU time"""
        return self.cpu_time
    
    def get_progress_percentage(self) -> float:
        """Get completion percentage"""
        if self.original_cpu_time == 0:
            return 100.0
        return ((self.original_cpu_time - self.cpu_time) / self.original_cpu_time) * 100
    
    def __str__(self) -> str:
        """String representation for display in list command"""
        return f"{self.pid:<3} | {self.name:<10} | {self.cpu_time:<3} | {self.memory:<3} | {self.priority:<4} | {self.state.value}"
    
    def __repr__(self) -> str:
        """Detailed string representation for debugging"""
        return (f"Process(pid={self.pid}, name='{self.name}', "
                f"cpu_time={self.cpu_time}, memory={self.memory}, "
                f"priority={self.priority}, state={self.state.value})")
    
    @staticmethod
    def reset_pid_counter():
        """Reset the PID counter (useful for testing)"""
        Process._pid_counter = 1
    
    @staticmethod
    def get_table_header() -> str:
        """Get formatted table header for process listing"""
        return "PID | Nome       | CPU | MEM | PRIO | Estado"
    
    @staticmethod
    def get_table_separator() -> str:
        """Get table separator line"""
        return "-" * 50