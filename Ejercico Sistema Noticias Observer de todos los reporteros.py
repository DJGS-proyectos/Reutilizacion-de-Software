from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List


# DATOS: objeto que transporta la noticia del reportero a los suscriptores.
@dataclass(frozen=True)
class Noticia:
    reportero: str
    contenido: str


# OBSERVER: contrato común que implementan todos los canales de difusión.
class Suscriptor(ABC):
    """Interfaz Observer: recibe las noticias publicadas."""
    @abstractmethod
    def actualizar(self, noticia: Noticia) -> None:
        pass


# OBSERVADOR CONCRETO: recibe la noticia y la muestra en la web.
class CanalWeb(Suscriptor):
    def actualizar(self, noticia: Noticia) -> None:
        print(f"Web - {noticia.contenido}")


# OBSERVADOR CONCRETO: recibe la noticia y la muestra en televisión.
class CanalTV(Suscriptor):
    def actualizar(self, noticia: Noticia) -> None:
        print(f"TV - {noticia.contenido}")


# OBSERVADOR CONCRETO: recibe la noticia y la muestra en la aplicación.
class NotificacionApp(Suscriptor):
    def actualizar(self, noticia: Noticia) -> None:
        print(f"App - {noticia.contenido}")


# SUJETO / OBSERVABLE: administra suscriptores y los notifica al publicar.
class Reportero:
    """Sujeto/Observable: mantiene suscriptores y notifica al publicar."""
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self._suscriptores: List[Suscriptor] = []

    # Registra un observador para que reciba las próximas noticias.
    def suscribir(self, suscriptor: Suscriptor) -> None:
        if suscriptor not in self._suscriptores:
            self._suscriptores.append(suscriptor)

    # Retira un observador para que deje de recibir notificaciones.
    def cancelar_suscripcion(self, suscriptor: Suscriptor) -> None:
        if suscriptor in self._suscriptores:
            self._suscriptores.remove(suscriptor)

    # Crea la noticia y avisa a todos los observadores registrados.
    def publicar(self, contenido: str) -> None:
        noticia = Noticia(self.nombre, contenido)
        print(f"Esperando noticia: {self.nombre} - {contenido}")
        for suscriptor in self._suscriptores:
            suscriptor.actualizar(noticia)


# CONFIGURACIÓN: crea los reporteros y canales, y los conecta mediante suscripciones.
class SistemaNoticias:
    """Configura cuatro reporteros y los tres canales de difusión."""
    def __init__(self) -> None:
        self.reporteros = [
            Reportero("Reportero 1"),
            Reportero("Reportero 2"),
            Reportero("Reportero 3"),
            Reportero("Reportero 4"),
        ]
        self.suscriptores: List[Suscriptor] = [
            CanalWeb(),
            CanalTV(),
            NotificacionApp(),
        ]
        for reportero in self.reporteros:
            for suscriptor in self.suscriptores:
                reportero.suscribir(suscriptor)

    # DEMOSTRACIÓN: publica cuatro noticias desde reporteros diferentes.
    def ejecutar_demo_completa(self) -> None:
        """Publica una noticia desde cada uno de los cuatro reporteros."""
        noticias = [
            "La bolsa ha caído",
            "Se anuncian nuevas medidas económicas",
            "El Real Madrid de nuevo gana la Champions",
            "Se presenta una nueva tecnología educativa",
        ]

        for reportero, contenido in zip(self.reporteros, noticias):
            reportero.publicar(contenido)
            print()



# PUNTO DE ENTRADA: construye el sistema y ejecuta la demostración.
if __name__ == "__main__":
    sistema = SistemaNoticias()
    sistema.ejecutar_demo_completa()
