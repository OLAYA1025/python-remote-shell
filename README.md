# 💻 Cliente-Servidor con Python (Ejecución de Comandos Remota)

Este proyecto implementa una sencilla aplicación **cliente-servidor** en Python que permite **ejecutar comandos del sistema operativo de forma remota** desde un cliente hacia un servidor, ver la salida de los comandos, cambiar de directorio, y finalizar la sesión.

---

## 🧩 Archivos

- **`servidor.py`** → Ejecuta comandos recibidos desde el cliente.
- **`cliente.py`** → Envía comandos al servidor y muestra las respuestas.

---

## ⚙️ Requisitos

- Python **3.8 o superior**
- Ambos equipos (cliente y servidor) deben tener acceso en red entre sí.
- El puerto usado por defecto es **65432** (puede cambiarse en el código si se requiere).

---

## 🚀 Instrucciones de uso

### 1️⃣ Iniciar el servidor

En la máquina que actuará como servidor, abre una terminal y ejecuta:

```bash
python servidor.py
```

Verás algo similar a:

```
Conectado desde ('192.168.1.10', 51234)
```

El servidor esperará comandos de un cliente conectado.

---

### 2️⃣ Cómo ejecutar el cliente

En la máquina cliente (puede ser la misma máquina para pruebas), abre una terminal y ejecuta:

```bash
python cliente.py
```

Al ejecutarlo te pedirá que ingreses la IP del servidor:

```
ingrese la ip a la que se quiere conectar:
```

- Si el servidor está en la **misma máquina** (prueba local), escribe:
  ```
  127.0.0.1
  ```
- Si el servidor está en **otra máquina de la misma red local**, escribe la IP privada del servidor, por ejemplo:
  ```
  192.168.1.10
  ```

Ejemplo de sesión de conexión (cliente):
```
$ python cliente.py
ingrese la ip a la que se quiere conectar: 192.168.1.10
/home/user> 
```


---

## 🧠 Comandos disponibles

Una vez conectado, podrás escribir comandos como si estuvieras en una terminal:

| Comando | Descripción |
|----------|--------------|
| `cd <ruta>` | Cambia de directorio en el servidor |
| Cualquier otro comando del sistema | Se ejecuta y devuelve su salida |
| `exit` o `quit` | Finaliza la conexión |


---

## 📡 Funcionamiento interno

1. El **cliente** envía una cadena de texto con el comando ingresado.
2. El **servidor**:
   - Interpreta el comando.
   - Si es `cd`, cambia de directorio.
   - Si es `exit`, termina la conexión.
   - En cualquier otro caso, ejecuta el comando
3. El cliente muestra la salida recibida en su consola.

---

## 🧑‍💻 Autor

Proyecto de práctica desarrollado por **Jeronimo Olaya**,  
como parte de ejercicios de programación en Python y redes.

---
