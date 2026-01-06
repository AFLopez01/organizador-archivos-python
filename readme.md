# 📂 Organizador automático de archivos en Python

## 📌 ¿Qué hace este proyecto?

Este proyecto es un **script en Python convertido en ejecutable (.exe)** que organiza automáticamente los archivos de una carpeta según su **extensión**.

Cuando se ejecuta:
- Analiza todos los archivos de la carpeta donde se encuentra
- Crea subcarpetas según la extensión (`pdf`, `jpg`, `txt`, etc.)
- Mueve cada archivo a su carpeta correspondiente

Ejemplo:
```
📁 Carpeta
 ├── archivo.pdf   → 📁 pdf
 ├── imagen.png    → 📁 png
 ├── notas.txt     → 📁 txt
```

---

## 🛠️ Tecnologías usadas

- Python 3.13
- Librerías estándar:
  - `os`
  - `shutil`
  - `sys`
- PyInstaller (para crear el ejecutable)

---

## ▶️ Cómo usarlo

### Opción 1: Usar el ejecutable (.exe)

1. Copia `organizador.exe` dentro de la carpeta que quieras ordenar
2. Haz doble clic en el archivo
3. Los archivos se organizarán automáticamente

⚠️ El ejecutable **no se mueve a sí mismo** ni afecta otros `.exe`.

---

### Opción 2: Usar el script en Python

1. Asegúrate de tener Python instalado
2. Coloca `organizador.py` en la carpeta que quieras organizar
3. Ejecuta en la terminal:

```bash
python organizador.py
```

---

## 🧪 Ejemplo de uso

Antes de ejecutar:
```
📁 Descargas
 ├── foto.jpg
 ├── documento.pdf
 ├── musica.mp3
```

Después de ejecutar:
```
📁 Descargas
 ├── 📁 jpg
 │   └── foto.jpg
 ├── 📁 pdf
 │   └── documento.pdf
 ├── 📁 mp3
     └── musica.mp3
```

---

## 📁 Estructura del proyecto

```
Project 1/
 ├── organizador.py
 ├── README.md
 ├── dist/
 │   └── organizador.exe
```

---

## 🚀 Posibles mejoras

- Interfaz gráfica (GUI)
- Agrupar por categorías (Imágenes, Documentos, Música)
- Opción para ignorar extensiones
- Logs de ejecución

---

## 👤 Autor

Proyecto creado como práctica de automatización en Python.

