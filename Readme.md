## Face_detector con OpenCV (Haar Cascades)
Este proyecto implementa un sistema de seguimiento de ojos y detección facial en tiempo real utilizando la librería **OpenCV** y clasificadores de **Haar Cascades**.

## Tecnologías y Conceptos
**Python**: Lenguaje principal.
**OpenCV (Computer Vision)**: Procesamiento de imagen.
**Haar Feature-based Cascade Classifiers**: Algoritmo utilizado para la detección de objetos (caras y ojos) basado en el aprendizaje automático.
**WSL2 (Windows Subsystem for Linux)**: Entorno de desarrollo para simulación de servidores.

## ¿Cómo funciona?
Este proyecto utiliza Haar Cascades, una técnica de detección de objetos basada en aprendizaje automático.
**Carga de modelos**: El script carga archivos .xml pre-entrenados que contienen las características de una cara y unos ojos.
**Procesamiento**: Convierte el flujo de video a escala de grises para reducir el coste computacional.
**Detección**: Aplica los clasificadores para identificar las regiones de interés (ROI) y dibujar rectángulos alrededor de ellas.

## Requisitos previos
Para ejecutar este proyecto, asegúrate de tener instalado Python y las librerías necesarias:
python3 --version
pip install opencv-python

## Problematica del proyecto
Al usar la terminal wsl esta no tiene acceso al hardware de nuestro dispositivo por lo que tendremos que enlazar tu cámara web física al entorno de Linux, ya que Windows bloquea el acceso por defecto.
Para ello hay q seguir estos pasos:
    1. Abre PowerShell como Administrador en Windows.
    2. usbipd list (te dara una lista y buscas integrated camara y te quedas con el numero, en mi caso 1-8)
    3. usbipd bind --busid 1-8 (comparte la camara)
    4. usbipd attach --wsl --busid 1-8 (la enlaza a wsl)



