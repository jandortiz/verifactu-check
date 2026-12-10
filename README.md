# verifactu-check

Comprueba que los registros VERI\*FACTU de un programa de facturación tienen la huella bien calculada y la cadena sin roturas.

Con VERI\*FACTU, cada programa de facturación genera un registro por cada factura que emite. Ese registro lleva una **huella**: un resumen de 64 caracteres, calculado con SHA-256 a partir de algunos de sus datos y de la huella del registro anterior. Así los registros quedan encadenados, y si alguien modifica uno después de generarlo, su huella deja de coincidir.

El cálculo sigue reglas exactas, fijadas por la [Orden HAC/1177/2024](https://www.boe.es/buscar/act.php?id=BOE-A-2024-22138) y por la especificación técnica de la Agencia Tributaria. Si el programa calcula la huella con los campos en otro orden, o con un formato distinto del que escribe en el XML, no se produce ningún error al generar el registro. Aun así, la cadena queda rota, y nadie lo nota hasta que alguien la comprueba.

**verifactu-check** está pensado para quien desarrolla ese programa. Recalcula cada huella por su cuenta, comprueba que cada registro apunta al anterior y señala el registro en el que la cadena deja de cuadrar. Así el error aparece en las pruebas del programa el mismo día en que se introduce.

## Estado

El proyecto está en desarrollo y todavía no tiene ninguna versión publicada, así que aún no se puede instalar. Lo primero que se está construyendo es el cálculo de la huella, que se comprueba con los ejemplos oficiales de la Agencia Tributaria.

Si encuentras un error o tienes una sugerencia, abre una incidencia en este repositorio.

## Alcance

Cuando esté terminada, la herramienta leerá uno o varios archivos XML con registros de alta y de anulación, en el orden en que se generaron. Con ellos entregará un informe con lo que cuadra, lo que falla y lo que no se pudo comprobar. El informe se podrá leer en la terminal o procesar en formato JSON desde la integración continua.

Hay cosas que verifactu-check no hace, a propósito:

- Solo lee registros: no los genera, no los firma y no los envía a la Agencia Tributaria.
- No es un sistema informático de facturación, y no emite la declaración responsable que la normativa exige a quien produce esos sistemas.
- Un informe sin hallazgos indica que en esos archivos no hay incoherencias. No certifica que el programa cumpla la normativa, ni que no falte ningún registro.

Es un proyecto independiente, sin relación con la Agencia Tributaria, y no constituye asesoramiento jurídico.

## Desarrollo

Hace falta Python 3.12 o posterior y [uv](https://docs.astral.sh/uv/). Con el repositorio clonado, desde su carpeta:

```bash
uv sync             # prepara el entorno con las dependencias de desarrollo
uv run pytest       # ejecuta las pruebas
uv run ruff check   # revisa el código con el linter
uv run ruff format  # aplica el formato del proyecto
```

## Licencia

MIT. El texto completo está en [LICENSE](LICENSE).
