"""Contain the hash profile.

Version 0.1.2 of the AEAT specification 'Detalle de las especificaciones
técnicas para generación de la huella o hash de los registros de facturación'
located at: https://www.agenciatributaria.es/static_files/AEAT_Desarrolladores/EEDD/IVA/VERI-FACTU/Veri-Factu_especificaciones_huella_hash_registros.pdf
"""

from dataclasses import dataclass
from enum import Enum


class RecordType(Enum):
    REGISTRATION = "registration"
    CANCELLATION = "cancellation"


@dataclass(frozen=True)
class HashProfile:
    version: str
    algorithm: str
    registration_fields: tuple[str, ...]
    cancellation_fields: tuple[str, ...]


PROFILE_0_1_2 = HashProfile(
    version="0.1.2",
    algorithm="sha256",
    registration_fields=(
        "IDEmisorFactura",
        "NumSerieFactura",
        "FechaExpedicionFactura",
        "TipoFactura",
        "CuotaTotal",
        "ImporteTotal",
        "Huella",
        "FechaHoraHusoGenRegistro",
    ),
    cancellation_fields=(
        "IDEmisorFacturaAnulada",
        "NumSerieFacturaAnulada",
        "FechaExpedicionFacturaAnulada",
        "Huella",
        "FechaHoraHusoGenRegistro",
    ),
)
