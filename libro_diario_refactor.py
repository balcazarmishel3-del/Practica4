from typing import Dict, List


class LibroDiario:
    """
    Clase que representa un libro diario contable.
    Permite registrar ingresos y egresos y obtener un resumen financiero.
    """

    TIPO_INGRESO = "ingreso"
    TIPO_EGRESO = "egreso"
    TIPOS_VALIDOS = {TIPO_INGRESO, TIPO_EGRESO}

    def __init__(self) -> None:
        """
        Inicializa el libro diario con una lista vacía de transacciones.
        """
        self.transacciones: List[Dict[str, object]] = []

    def agregar_transaccion(
        self,
        fecha: str,
        descripcion: str,
        monto: float,
        tipo: str,
    ) -> None:
        """
        Agrega una transacción validada al libro diario.

        :param fecha: Fecha de la transacción.
        :param descripcion: Descripción de la transacción.
        :param monto: Monto positivo de la transacción.
        :param tipo: Tipo de transacción ('ingreso' o 'egreso').
        :raises ValueError: Si el tipo o monto son inválidos.
        """
        if tipo not in self.TIPOS_VALIDOS:
            raise ValueError("Tipo de transacción inválido")

        if monto <= 0:
            raise ValueError("El monto debe ser un valor positivo")

        self.transacciones.append(
            {
                "fecha": fecha,
                "descripcion": descripcion,
                "monto": monto,
                "tipo": tipo,
            }
        )

    def calcular_resumen(self) -> Dict[str, float]:
        """
        Calcula el total de ingresos y egresos.

        :return: Diccionario con los totales de ingresos y egresos.
        """
        ingresos = 0.0
        egresos = 0.0

        for transaccion in self.transacciones:
            if transaccion["tipo"] == self.TIPO_INGRESO:
                ingresos += float(transaccion["monto"])
            else:
                egresos += float(transaccion["monto"])

        return {
            "ingresos": ingresos,
            "egresos": egresos,
        }
