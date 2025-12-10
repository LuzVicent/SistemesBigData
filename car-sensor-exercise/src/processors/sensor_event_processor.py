from config import settings

class SensorEventProcessor:
    def __init__(self):
        pass

    def process(self,event):
        """ TODO: realizar el procesamiento del evento que se recibe por WebSocket """
        """ todas las conexiones a las bases de datos estan accesibles mediante la variable settings """
        print(event)