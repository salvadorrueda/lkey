#!/usr/bin/env python3
import cv2
import datetime
import os
import numpy as np
import webbrowser

def main():
    # Inicialitza la captura de vídeo (0 és normalment la webcam integrada)
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: No s'ha pogut obrir la webcam.")
        return

    # Configuració de la detecció del LED (Cian brillant)
    # Ajustem els rangs HSV basant-nos en les imatges proporcionades
    lower_cyan = np.array([80, 50, 200])
    upper_cyan = np.array([100, 255, 255])
    
    # Llindar de píxels per considerar que el LED està encès
    pixel_threshold = 500
    
    # Estat del LED per evitar obrir la web repetidament
    led_was_on = False

    print("Prems 's' per fer una captura de pantalla.")
    print("Prems 'q' per sortir.")
    print("Detecció de LED activa: s'obrirà la web quan s'encengui.")

    while True:
        # Captura fotograma a fotograma
        ret, frame = cap.read()

        if not ret:
            print("Error: No es pot rebre el fotograma (sortint...).")
            break

        # --- Lògica de detecció del LED ---
        # Convertim a HSV per a una millor detecció de color
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, lower_cyan, upper_cyan)
        
        # Comptem quants píxels cian hi ha
        cyan_pixels = cv2.countNonZero(mask)
        
        # Comprovar si el LED s'acaba d'encendre (transició de OFF a ON)
        if cyan_pixels > pixel_threshold:
            if not led_was_on:
                print(f"LED detectat! ({cyan_pixels} px). Obrint la web...")
                webbrowser.open("https://sirviendocodigo.com/")
                led_was_on = True
        else:
            led_was_on = False

        # Opcional: dibuixa un rectangle o cercle on es detecta el LED (per depuració)
        # Aquí simplement mostrem la màscara en una finestra petita si es volgués depurar
        # cv2.imshow('Mask', mask)

        # Mostra el fotograma resultant
        cv2.imshow('Webcam - Deteccio LED activa', frame)

        # Gestió de tecles
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):
            # Genera un nom de fitxer basat en la data i hora
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"captura_{timestamp}.png"
            
            # Desa la imatge
            cv2.imwrite(filename, frame)
            print(f"Captura desada com a {filename}")
        
        elif key == ord('q'):
            break

    # Quan tot estigui fet, allibera la captura
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
