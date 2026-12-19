class AlarmaSeguridad:
    """Representa una alarma de seguridad del mundo real."""

    def _init_(self, marca, modelo, ubicacion, num_sensores):
        # Atributos
        self.marca = marca
        self.modelo = modelo
        self.ubicacion = ubicacion
        self.num_sensores = num_sensores
        self.armada = False
        self.sirena_activa = False
# Método 1
    def armar(self):
        if self.armada:
            print(f"[{self.modelo}] ya estaba armada.")
        else:
            self.armada = True
            print(f"[{self.modelo}] armada en {self.ubicacion}. "
                  f"Monitoreando {self.num_sensores} sensores.")

    # Método 2
    def desarmar(self):
        if not self.armada:
            print(f"[{self.modelo}] ya estaba desarmada.")
        else:
            self.armada = False
            self.sirena_activa = False
            print(f"[{self.modelo}] desarmada. Sirena apagada.")

    # Método 3
    def detectar_intrusion(self, sensor):
        if not self.armada:
           print(f"[{self.modelo}] {sensor} detectó movimiento, pero la alarma está desarmada.")
        else:
            self.sirena_activa = True
            print(f"[{self.modelo}] ¡ALERTA! Intrusión detectada por {sensor}. Sirena activada.")

    # Método 4
    def mostrar_info(self):
        estado = "armada" if self.armada else "desarmada"
        sirena = "sonando" if self.sirena_activa else "apagada"
        print("-" * 40)
        print(f"Marca:        {self.marca}")
        print(f"Modelo:       {self.modelo}")
        print(f"Ubicación:    {self.ubicacion}")
        print(f"Sensores:     {self.num_sensores}")
        print(f"Estado:       {estado}")
        print(f"Sirena:       {sirena}")
        print("-" * 40)


if __name__== "_main_":
    # Objeto 1
    alarma1 = AlarmaSeguridad("Hikvision", "AX PRO", "Casa - planta baja", 6)
    # Objeto 2
    alarma2 = AlarmaSeguridad("Ajax", "Hub 2", "Local comercial", 10)

    alarma1.armar()
    alarma1.detectar_intrusion("sensor PIR de sala")
    alarma2.detectar_intrusion("contacto de puerta")  # desarmada: no suena
    alarma2.armar()
    alarma2.detectar_intrusion("contacto de puerta")
    alarma1.desarmar()

    alarma1.mostrar_info()
    alarma2.mostrar_info()
