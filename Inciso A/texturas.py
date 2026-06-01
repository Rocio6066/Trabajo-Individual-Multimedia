from PIL import Image
import numpy as np

def clasificar_todo_pixel_por_pixel(ruta_original, ruta_resultado):

    img = Image.open(ruta_original).convert("RGB")
    matriz = np.array(img, dtype=np.int32) 
    alto, ancho, canales = matriz.shape
    print(f"Iniciando ({ancho}x{alto} píxeles)...")

    PATRON_CESPED  = np.array([35, 95, 35])    
    PATRON_TIERRA  = np.array([125, 100, 75])   
    PATRON_CEMENTO = np.array([150, 150, 150]) 
    PATRON_AGUA    = np.array([15, 25, 30])     

    resultado = np.zeros((alto, ancho, 3), dtype=np.uint8)

    for y in range(alto):
            
        for x in range(ancho):
            rgb_pixel = matriz[y, x][:3]

            dist_cesped  = np.linalg.norm(rgb_pixel - PATRON_CESPED)
            dist_tierra  = np.linalg.norm(rgb_pixel - PATRON_TIERRA)
            dist_cemento = np.linalg.norm(rgb_pixel - PATRON_CEMENTO)
            dist_agua    = np.linalg.norm(rgb_pixel - PATRON_AGUA)
            
            distancia_minima = min(dist_cesped, dist_tierra, dist_cemento, dist_agua)
            
            if distancia_minima == dist_cesped:
                resultado[y, x] = [0, 255, 0]     # 🟩 Verde
            elif distancia_minima == dist_tierra:
                resultado[y, x] = [139, 69, 19]   # 🟫 Marrón
            elif distancia_minima == dist_cemento:
                resultado[y, x] = [128, 128, 128] # ⬜ Gris
            else:
                resultado[y, x] = [0, 0, 139]     # 🟦 Azul

    img_final = Image.fromarray(resultado)
    img_final.save(ruta_resultado)
    print(f"¡Análisis completado al 100%! Imagen guardada como: {ruta_resultado}")

clasificar_todo_pixel_por_pixel("prueba3.png", "resultado.png")