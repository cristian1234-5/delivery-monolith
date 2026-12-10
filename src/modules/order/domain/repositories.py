# modulo order
''' Contratos abstractos (ABC) del módulo order:
- IOrderRepository: persistencia del agregado Pedido.
- ICatalogoRestaurantes: puerto de consulta hacia el módulo restaurant.
'''
from abc import ABC, abstractmethod
from datetime import time
from typing import Optional, List

from src.modules.order.domain.models import Pedido, RestauranteInfo, PlatoInfo


class ICatalogoRestaurantes(ABC):
    """Lo que order necesita del catálogo, sin conocer cómo lo guarda restaurant."""

    @abstractmethod
    def obtener_restaurante(self, restaurant_id: int, hora: time) -> Optional[RestauranteInfo]:
        pass

    @abstractmethod
    def obtener_plato(self, producto_id: int) -> Optional[PlatoInfo]:
        pass


class IOrderRepository(ABC):

    @abstractmethod
    def obtener_por_id(self, pedido_id: int) -> Optional[Pedido]:
        pass

    @abstractmethod
    def listar_todos(
        self, estado: Optional[str] = None, usuario_id: Optional[int] = None, skip: int = 0, limit: int = 50
    ) -> List[Pedido]:
        pass

    @abstractmethod
    def listar_por_repartidor(self, repartidor_id: int, skip: int = 0, limit: int = 50) -> List[Pedido]:
        pass

    @abstractmethod
    def guardar(self, pedido: Pedido) -> Pedido:
        pass
