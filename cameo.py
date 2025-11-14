import cv2
import filters
from managers import WindowManager, CaptureManager

class Cameo(object):
    
    def __init__(self):
        self._windowManager = WindowManager('Cameo',
                                            self.onKeypress)
        self._captureManager = CaptureManager(
            cv2.VideoCapture(1), self._windowManager, True)
        
        self._captureManager._capture.set(cv2.CAP_PROP_FPS, 60)

        # =====================================================================
        # LISTA 1: Filtros basados en Clases (para reemplazar self._curveFilter)
        # =====================================================================
        #
        # --- Filtros de Curva (Simulación de Película) ---
        #
        # filters.BGRPortraCurveFilter()
        # filters.BGRProviaCurveFilter()
        # filters.BGRVelviaCurveFilter()
        # filters.BGRCrossProcessCurveFilter()
        #
        # --- Filtros de Convolución (Kernel) ---
        #
        # filters.SharpenFilter()
        # filters.FindEdgesFilter()
        # filters.BlurFilter()
        # filters.EmbossFilter()
        #
        # =====================================================================
        # LISTA 2: Filtros basados en Funciones (como strokeEdges)
        # =====================================================================
        #
        # --- Filtros de Mezcla de Canales ---
        #       
        # filters.recolorRC(frame, frame)
        # filters.recolorRGV(frame, frame)
        # filters.recolorCMV(frame, frame)
        #
        # --- Filtro de Trazado de Bordes ---
        #
        # filters.strokeEdges(frame, frame)
        #
        self._curveFilter = filters.BGRPortraCurveFilter()
    
    def run(self):
        """Run the main loop."""
        self._windowManager.createWindow()
        while self._windowManager.isWindowCreated:
            self._captureManager.enterFrame()
            frame = self._captureManager.frame
            
            if frame is not None:
                # Esta es la modificación del Capítulo 3:
                # Aplicamos los filtros al frame
                filters.recolorCMV(frame, frame)
                self._curveFilter.apply(frame, frame)
            
            self._captureManager.exitFrame()
            self._windowManager.processEvents()
            
    def onKeypress(self, keycode):
        """Handle a keypress.
        
        space  -> Take a screenshot.
        tab    -> Start/stop recording a screencast.
        escape -> Quit.
        
        """
        if keycode == 32: # space
            self._captureManager.writeImage('screenshot.png')
        elif keycode == 9: # tab
            if not self._captureManager.isWritingVideo:
                self._captureManager.startWritingVideo(
                    'screencast.avi')
            else:
                self._captureManager.stopWritingVideo()
        elif keycode == 27: # escape
            self._windowManager.destroyWindow()

if __name__=="__main__":
    Cameo().run()