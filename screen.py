import mss
import numpy as np
import cv2

with mss.mss() as sct:
    monitor = sct.monitors[1]  # Pantalla principal
    
    while True:
        screenshot = sct.grab(monitor)
        img = np.array(screenshot)
        
        ##cv2.imshow("Captura de Pantalla", img)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cv2.destroyAllWindows()