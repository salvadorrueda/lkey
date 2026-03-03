# lkey
light keyboard keychain

## Configuració de l'entorn

Per executar l'aplicació de webcam, és recomanable utilitzar un entorn virtual per no interferir amb altres dependències del sistema.

### 1. Crear l'entorn virtual
Executa la següent comanda a la terminal (dins de la carpeta del projecte):
```bash
python3 -m venv venv
```

### 2. Activar l'entorn virtual
- **Linux / macOS**:
  ```bash
  source venv/bin/activate
  ```
- **Windows**:
  ```bash
  .\venv\Scripts\activate
  ```

### 3. Instal·lar les dependències
Un cop l'entorn estigui activat, instal·la OpenCV:
```bash
pip install opencv-python
```

## Ús de l'aplicació

Executa el script de la webcam:
```bash
python webcam_screenshot.py
```

- Prem **'s'** per fer una captura de pantalla.
- Prem **'q'** per sortir.

### Detecció de LED
L'aplicació inclou una funcionalitat de detecció de LED (específicament el color cian brillant). Quan es detecta que el LED s'encén, s'obrirà automàticament la pàgina web [https://sirviendocodigo.com/](https://sirviendocodigo.com/).
