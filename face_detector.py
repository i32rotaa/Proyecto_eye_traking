import cv2

# Cargar los clasificadores (deben estar en la misma carpeta que este script)
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')

# Inicializar la cámara
cap = cv2.VideoCapture(0)

# CONFIGURACIÓN CRÍTICA:
# Forzamos el formato MJPG para evitar las rayas verdes en entornos virtuales (WSL/VM)
cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    print("Error: No se pudo abrir la cámara. Verifica los permisos.")
    exit()

print("Cámara abierta. Detectando cara y ojos... Presiona 'q' para salir.")

while True:
    # Leer el frame de la cámara
    ret, frame = cap.read()
    if not ret:
        print("Error al leer el frame.")
        break

    # Convertir a escala de grises para el procesamiento
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detectar caras en la imagen completa
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(100, 100))

    for (x, y, w, h) in faces:
        # Dibujar rectángulo azul en la cara
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        
        # Region of Interest (ROI): Definir el área de búsqueda para los ojos
        # Esto optimiza el rendimiento buscando solo dentro de la cara
        roi_gray = gray[y:y + h, x:x + w]
        roi_color = frame[y:y + h, x:x + w]
        
        # Detectar ojos dentro de la cara
        eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.3, minNeighbors=10, minSize=(30, 30))
        
        for (ex, ey, ew, eh) in eyes:
            # Dibujar rectángulo verde en los ojos
            cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)

    # Mostrar la ventana final
    cv2.imshow('Eye Tracking - GitHub Project', frame)

    # Salir al presionar 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Liberar recursos
cap.release()
cv2.destroyAllWindows()
