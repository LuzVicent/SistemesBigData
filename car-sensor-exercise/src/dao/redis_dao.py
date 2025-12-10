import redis


class RedisDao:
    def __init__(self, hostname, port, database):
        self.__connection = redis.Redis(
            host=hostname,
            port=port,
            db=database,
            decode_responses=True
        )

#son metodos de una linea para que sea mas facil de modificar
    def set(self, key, value) -> any:
        return self.__connection.set(key, value)
    
    def increment(self, key):
        return self.__connection.incr(key)
    
    def get(self, key) -> any:
        return self.__connection.get(key)
    
    def close(self):
        self.__connection.close()

    """ TODO: crear los metodos necesarios para realizar las llamadas a Redis """

    def set_last_sensor(self, id: str, sensor_id: str):
        """Guarda el último sensor por el que pasó un vehículo."""
        key = f"last_sensor:{id}"
        return self.__connection.set(key, sensor_id)

    def get_last_sensor(self, id: str):
        """Obtiene el último sensor por el que pasó un vehículo."""
        key = f"last_sensor:{id}"
        return self.__connection.get(key)
