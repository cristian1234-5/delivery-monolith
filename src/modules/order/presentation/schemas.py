# modulo order
''' DTOs de Pydantic para validar entradas y salidas HTTP. '''
from datetime import datetime
from typing import List, Literal, Optional
from pydantic import BaseModel, ConfigDict, Field

EstadoPedido = Literal["Pendiente", "En_Preparacion", "En_Camino", "Entregado", "Cancelado"]


class ItemPedidoCreate(BaseModel):
    producto_id: int
    cantidad: int = Field(gt=0, description="Debe ser mayor a 0")


class PedidoCreate(BaseModel):
    # El cliente se toma del token: no se envía usuario_id.
    # Los precios NO se envían: el sistema los toma del catálogo.
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "restaurant_id": 1,
                "direccion_id": 1,
                "items": [{"producto_id": 1, "cantidad": 2}, {"producto_id": 2, "cantidad": 1}],
                "notas_cliente": "Sin cebolla",
            }
        }
    )

    restaurant_id: int
    direccion_id: int = Field(description="Una de sus direcciones (GET /api/v1/auth/me/direcciones)")
    items: List[ItemPedidoCreate] = Field(min_length=1, description="Al menos un plato")
    notas_cliente: Optional[str] = Field(default=None, max_length=500)


class PedidoEstadoUpdate(BaseModel):
    estado: EstadoPedido


class AsignarRepartidor(BaseModel):
    repartidor_id: int


class DetallePedidoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    detalle_pedido_id: Optional[int] = None
    producto_id: int
    cantidad: int
    precio_unitario: float
    subtotal: float


class PedidoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    pedido_id: int
    fecha_hora: Optional[datetime] = None
    usuario_id: int
    restaurant_id: int
    direccion_id: Optional[int] = None
    repartidor_id: Optional[int] = None
    estado: str
    subtotal: float = Field(description="Suma de precio_unitario x cantidad de cada ítem")
    sum_total: float = Field(description="Importe total del pedido")
    tiempo_estimado_min: int
    permite_cancelacion: bool
    notas_cliente: Optional[str] = None
    detalles: List[DetallePedidoResponse]
