# MiniSO - Operating System Simulator

This project implements a comprehensive Operating System simulator in Python that demonstrates core OS concepts including process management, scheduling algorithms, and system states.

## Project Structure
- `process.py` - Process class implementation with PID, name, CPU time, memory, priority, and state
- `scheduler.py` - Implementation of scheduling algorithms (FIFO, SJF, Round Robin, Priority)
- `os_simulator.py` - Main OS simulator with command interface
- `main.py` - Entry point for the application

## Features
- Process creation and management
- Multiple scheduling algorithms (FIFO, SJF, Round Robin, Priority)
- Process states (Ready, Running, Blocked, Finished)
- Command-line interface for system interaction
- Real-time process monitoring and visualization

## Commands
- `create <name>` - Create a new process
- `list` - List all processes and their states
- `run <algorithm>` - Execute scheduling (fifo, sjf, rr, prio)
- `block <PID>` - Block a process
- `unblock <PID>` - Unblock a process  
- `kill <PID>` - Terminate a process
- `exit` - Exit the simulator

## Progress
- [x] Project structure created
- [x] Process class implemented
- [x] Scheduling algorithms implemented
- [x] OS simulator with command interface implemented
- [x] Main execution file created
- [x] Documentation completed