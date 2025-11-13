#!/usr/bin/env python3
"""
MiniSO - Operating System Simulator
"""

import sys
import os
from os_simulator import OSSimulator

def print_banner():
    banner = """
    ╔══════════════════════════════════════════════════════╗
    ║                                                      ║
    ║              🖥️  MiniSO - OS Simulator               ║
    ║                                                      ║
    ║          Simulador de Sistema Operacional            ║
    ║                                                      ║
    ║  Demonstrando conceitos fundamentais de SO:          ║
    ║  • Gerenciamento de Processos                        ║
    ║  • Algoritmos de Escalonamento                       ║
    ║  • Estados de Processo                               ║
    ║  • Simulação de CPU e Memória                        ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
    """
    print(banner)

def show_quick_start():
    guide = """
    🚀 Guia Rápido:
    
    1. Crie alguns processos:
       SO> create chrome
       SO> create vscode
       SO> create spotify
    
    2. Liste os processos:
       SO> list
    
    3. Execute um algoritmo de escalonamento:
       SO> run fifo    (First In First Out)
       SO> run sjf     (Shortest Job First)
       SO> run rr      (Round Robin)
       SO> run prio    (Priority)
    
    4. Gerencie processos:
       SO> block <PID>     (Bloquear processo)
       SO> unblock <PID>   (Desbloquear processo)
       SO> kill <PID>      (Terminar processo)
    
    5. Obtenha ajuda:
       SO> help
    
    6. Sair:
       SO> exit
    
    ═══════════════════════════════════════════════════════
    """
    print(guide)

def check_requirements():
    try:
        # checa versão do Python
        if sys.version_info < (3, 6):
            print("❌ Erro: Python 3.6 ou superior é necessário.")
            print(f"   Versão atual: {sys.version}")
            return False
        
        # checa módulos necessários
        required_modules = ['random', 'time', 'enum', 'abc', 'typing']
        for module in required_modules:
            try:
                __import__(module)
            except ImportError:
                print(f"❌ Erro: Módulo '{module}' não encontrado.")
                return False
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao verificar requisitos: {e}")
        return False

def main():
    try:
        # Limpar tela
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # Print banner
        print_banner()
        
        # Checar requisitos do sistema
        if not check_requirements():
            print("\n❌ Requisitos não atendidos. Verifique sua instalação do Python.")
            return 1
        
        # Mostrar guia rápido
        show_quick_start()
        
        # Perguntar se o usuário quer ver o guia
        try:
            response = input("Pressione Enter para continuar ou 'q' para sair: ").strip().lower()
            if response == 'q':
                print("👋 Até logo!")
                return 0
        except (KeyboardInterrupt, EOFError):
            print("\n👋 Até logo!")
            return 0
        
        # Limpar tela novamente
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # Iniciar o simulador de SO
        print("🔄 Inicializando o simulador...")
        simulator = OSSimulator()
        
        # Executar o loop principal da simulação
        simulator.run()
        
        return 0
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrompido pelo usuário.")
        return 130
    except Exception as e:
        print(f"\n❌ Erro fatal: {e}")
        import traceback
        traceback.print_exc()
        return 1

def demo_mode():
    print("🎯 Modo Demonstração - MiniSO")
    print("=" * 50)
    
    simulator = OSSimulator()
    
    # Create demo processes
    demo_commands = [
        ("create chrome", "Criando processo Chrome..."),
        ("create vscode", "Criando processo VS Code..."),
        ("create spotify", "Criando processo Spotify..."),
        ("list", "Listando processos criados..."),
        ("run fifo", "Executando algoritmo FIFO..."),
        ("list", "Estado final dos processos...")
    ]
    
    print("\n🎬 Executando demonstração automática:")
    print("-" * 40)
    
    for command, description in demo_commands:
        print(f"\n{description}")
        print(f"SO> {command}")
        
        cmd, args = simulator.parse_command(command)
        result = simulator.execute_command(cmd, args)
        print(result)
        
        input("\nPressione Enter para continuar...")
    
    print("\n✅ Demonstração concluída!")

if __name__ == "__main__":
    # checa se o modo demo foi solicitado
    if len(sys.argv) > 1 and sys.argv[1].lower() in ['demo', '--demo', '-d']:
        demo_mode()
    else:
        sys.exit(main())