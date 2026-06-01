import cv2
import numpy as np

ruta_imagen = 'prueba2.jpeg'  
imagen_original = cv2.imread(ruta_imagen)

if imagen_original is None:
    print("Error: No se encontró la imagen.")
    exit()

alto, ancho, canales = imagen_original.shape

pasadas = 3 
imagen_en_proceso = imagen_original.copy()

print(f"Iniciando... Aplicando filtro 3x3 por {pasadas} veces.")

for pasada in range(pasadas):
    nueva_capa_filtrada = np.zeros((alto, ancho, canales), dtype=np.uint8)
    
    for i in range(1, alto - 1):
        for j in range(1, ancho - 1):
            
            for c in range(canales):
                ventana = imagen_en_proceso[i-1:i+2, j-1:j+2, c]
                
                promedio = np.sum(ventana) / 9.0
                nueva_capa_filtrada[i, j, c] = int(round(promedio))
            
    nueva_capa_filtrada[0, :, :] = imagen_en_proceso[0, :, :]
    nueva_capa_filtrada[alto-1, :, :] = imagen_en_proceso[alto-1, :, :]
    nueva_capa_filtrada[:, 0, :] = imagen_en_proceso[:, 0, :]
    nueva_capa_filtrada[:, ancho-1, :] = imagen_en_proceso[:, ancho-1, :]
    
    imagen_en_proceso = nueva_capa_filtrada.copy()
    print(f"-> Pasada {pasada + 1}/{pasadas} completada.")

cv2.imwrite('resultado.jpg', imagen_en_proceso)

print("\n¡Proceso terminado!")