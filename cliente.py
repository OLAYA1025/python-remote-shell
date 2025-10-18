import socket

HOST = input("ingrese la ip a la que se quiere conectar: ")  # el servidor al que te quieres conectar
PORT = 65432        # puesto usado por el servidor

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    data = s.recv(1024)
    # se recibe como primer mensaje la ruta actual
    current_dir = data.decode()
    while True:
        
        
        msj = input(f"{current_dir}> ")
        s.sendall(msj.encode())
        data = s.recv(30720)  # recibir respuesta del servidor
        respuesta = data.decode()
        if respuesta == "exit":
            break
        if respuesta.startswith("ruta "):
            # actualizar ruta
            current_dir = respuesta.split(" ", 1)[1]
            continue
        print(respuesta)