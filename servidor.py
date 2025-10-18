import os
import shlex
import socket
import subprocess



    


def obtener_ip_privada(dst_ip="8.8.8.8", dst_port=80, fallback="127.0.0.1"):
   
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect((dst_ip, dst_port))
            ip = s.getsockname()[0]
        except Exception:
            ip = fallback
    return ip






HOST = obtener_ip_privada()  # La IP del servidor al que te quieres conectar
PORT = 65432        # El puerto usado por el servidor


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    conn, addr = s.accept()
    with conn:
        print('Conectado desde', addr)
        

        current_dir = os.getcwd()  # Directorio inicial
        conn.sendall(current_dir.encode()) # enviar la ruta actual al cliente
        while True:
            data = conn.recv(2048)
            cmd = data.decode()
            #cmd = input(f"{current_dir}> ")  # Mostrar ruta actual
            if not cmd.strip():
                continue

            partes = shlex.split(cmd)
            comando = partes[0]

            # Salir
            if comando in ["exit", "quit"]:
                conn.sendall(b"exit")
                print("Saliendo...")
                break

            # Cambiar directorio
            elif comando == "cd":
                if len(partes) > 1:
                    new_path = os.path.abspath(os.path.join(current_dir, partes[1]))
                    if os.path.isdir(new_path):
                        current_dir = new_path
                        conn.sendall(f"ruta {current_dir}".encode())
                    else:
                        conn.sendall(b"Directorio no encontrado.")
                else:
                    conn.sendall(b"Uso: cd <directorio>")

           
            # Ejecutar comando externo
            else:
                  # capturar salida y enviarla al cliente
                try:
                    proc = subprocess.run(cmd, shell=True, cwd=current_dir, capture_output=True, text=True)
                    salida = proc.stdout + proc.stderr
                    if not salida:
                        salida = "(sin salida)\n"
                    conn.sendall(salida.encode())
                except Exception as e:
                    conn.sendall(f"Error al ejecutar: {e}".encode())

    