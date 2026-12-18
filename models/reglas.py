"""Reglas de rdl_verificar_precio que no dependen de Odoo (las comunes se toman de rdl_pos_verificar_precio, sin cambiarlo).

Charly, 2026-12-18 (chat del Coordinador de Odoo): «¿podemos tener este verificador de precios fuera de los puntos de venta para que los
usuarios de Odoo lo puedan abrir en todo momento…?». Y: «sí, con el ícono en la barra de arriba».
1.0.1, Charly, 2026-12-18: «sí, que salgan todas las empresas palomeadas y que también salgan todas las listas de precios activas para
las empresas palomeadas».
"""

MSG_SOLO_INTERNOS = "Solo los usuarios internos de Odoo pueden verificar precios."
MSG_EMPRESA = "No tienes permitida alguna de las empresas palomeadas arriba a la derecha."
MSG_SIN_LISTAS = "No hay listas de precios activas para las empresas palomeadas."
MSG_LISTA_FALLO = "no se pudo calcular"


def empresas_permitidas(empresas_ids, permitidas_ids):
    """True si hay al menos una empresa palomeada y TODAS son de las permitidas del usuario."""
    permitidas = set(permitidas_ids or ())
    empresas = list(empresas_ids or ())
    return bool(empresas) and all(e in permitidas for e in empresas)


def existencias_por_empresa(grupos, formatear=str):
    """grupos: [(empresa, [(almacén, cantidad)])], en el orden del selector.

    Regresa (empresas, total_texto): empresas = [{empresa, almacenes: [{almacen, texto}], subtotal}].
    formatear: cómo se escribe una cantidad (el servidor usa cantidad_texto de rdl_pos_verificar_precio).
    """
    salida, total = [], 0.0
    for empresa, filas in grupos:
        subtotal = sum(c for _a, c in filas)
        total += subtotal
        salida.append({
            "empresa": empresa,
            "almacenes": [{"almacen": a, "texto": formatear(c)} for a, c in filas],
            "subtotal": formatear(subtotal),
        })
    return salida, formatear(total)
