import subprocess
import sys

def run_command(command):
    try:
        result = subprocess.run(command, check=True, text=True, capture_output=True, shell=True)
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error al ejecutar: {' '.join(command) if isinstance(command, list) else command}")
        print(f"Detalle del error:\n{e.stderr}")
        return False

def main():
    print("=== Automatizador de Git (Commit y Push) ===")
    
    # Pedir el mensaje del commit
    commit_message = input("Introduce el mensaje para el commit (o presiona Enter para cancelar): ").strip()
    
    if not commit_message:
        print("Operación cancelada. El mensaje de commit no puede estar vacío.")
        sys.exit(0)
    
    print("\n1. Agregando todos los archivos modificados/nuevos...")
    if not run_command("git add ."):
        print("Fallo en 'git add .'")
        sys.exit(1)
        
    print("2. Creando el commit...")
    if not run_command(f'git commit -m "{commit_message}"'):
        print("Fallo al crear el commit (es posible que no haya cambios nuevos).")
        sys.exit(1)
        
    print("3. Subiendo cambios a GitHub (git push)...")
    if not run_command("git push"):
        print("Fallo al subir los cambios con 'git push'. Verifica tu conexión o credenciales.")
        sys.exit(1)
        
    print("\n¡Éxito! Todos los cambios han sido agregados, confirmados y subidos a GitHub.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProceso interrumpido por el usuario.")
        sys.exit(0)
