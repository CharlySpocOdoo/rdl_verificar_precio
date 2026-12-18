"""Verificador de precios de la barra de arriba de Odoo: el lado del servidor.

Reutiliza, SIN cambiarlo, lo de rdl_pos_verificar_precio: sus reglas (reglas.py) y su búsqueda y existencias (métodos _rdl_ de pos.config,
que no dependen de un PdV; se llaman una vez por empresa). El precio se calcula aquí: el del PdV usa la posición fiscal del PdV y sus dos
listas, y aquí salen todas las listas activas.

1.0.1 (Charly, 2026-12-18): todas las empresas palomeadas arriba (self.env.companies) y todas las listas activas de esas empresas o sin
empresa. Ya no hay listas en Ajustes generales.

Solo LEE: no escribe nada en Odoo.
"""
import logging

from odoo import api, models
from odoo.exceptions import AccessError
from odoo.tools.misc import formatLang

from odoo.addons.rdl_pos_verificar_precio.models.reglas import (ENCONTRADO, cantidad_texto, elegir_producto, etiqueta_iva,
                                                                 limpiar_codigo, mensaje_busqueda)

from .reglas import MSG_EMPRESA, MSG_LISTA_FALLO, MSG_SIN_LISTAS, MSG_SOLO_INTERNOS, empresas_permitidas, existencias_por_empresa

_logger = logging.getLogger(__name__)


class RdlVerificarPrecio(models.AbstractModel):
    _name = "rdl.verificar.precio"
    _description = "Verificador de precios (barra de arriba)"

    @api.model
    def rdl_verificar(self, codigo):
        """Lo llama la ventana del ícono «Verificar precio». Regresa SOLO: empresas, nombre, SKU, unidad, los precios de las listas y las
        existencias por almacén de cada empresa palomeada."""
        if not self.env.user.has_group("base.group_user"):
            raise AccessError(MSG_SOLO_INTERNOS)
        principal = self.env.company
        # Las palomeadas, en el orden del selector (el de res.company: sequence, name).
        palomeadas = self.env["res.company"].sudo().search([("id", "in", self.env.companies.ids)])
        if principal not in palomeadas or not empresas_permitidas(palomeadas.ids, self.env.user.company_ids.ids):
            raise AccessError(MSG_EMPRESA)
        nombres_empresas = palomeadas.mapped("name")

        codigo, error = limpiar_codigo(codigo)
        if error:
            return {"ok": False, "empresas": nombres_empresas, "mensaje": error}

        Pos = self.env["pos.config"]   # solo sus métodos _rdl_ (búsqueda y existencias), una empresa a la vez; leen con sudo
        por_barras, por_sku = set(), set()
        for empresa in palomeadas:
            por_barras |= Pos._rdl_por_codigo_barras(codigo, empresa)
            por_sku |= Pos._rdl_por_sku(codigo, empresa)
        decision = elegir_producto(por_barras, por_sku)
        if decision[0] != ENCONTRADO:
            return {"ok": False, "empresas": nombres_empresas, "codigo": codigo, "mensaje": mensaje_busqueda(decision, codigo)}

        producto = self.env["product.product"].sudo().with_company(principal).browse(decision[1])
        grupos = [(empresa.name, Pos._rdl_existencias(producto, empresa)) for empresa in palomeadas]
        por_empresa, total = existencias_por_empresa(grupos, cantidad_texto)
        listas = self.env["product.pricelist"].sudo().search(
            [("company_id", "in", palomeadas.ids + [False])], order="sequence, name, id")
        return {
            "ok": True,
            "empresas": nombres_empresas,
            "codigo": codigo,
            "nombre": producto.with_context(display_default_code=False).display_name,
            "sku": producto.default_code or "",
            "unidad": producto.uom_id.name or "",
            "precios": [self._rdl_precio(lista, producto, principal) for lista in listas],
            "sin_listas": "" if listas else MSG_SIN_LISTAS,
            "existencias_por_empresa": por_empresa,
            "varias_empresas": len(por_empresa) > 1,
            "total": total,
        }

    def _rdl_precio(self, lista, producto, principal):
        """Precio de 1 pieza (unidad del producto) en la lista, en su moneda, con los impuestos del producto en la empresa principal (sin
        posición fiscal), ya sea que vengan incluidos o se sumen. La lista se calcula con su propia empresa, o la principal si no tiene."""
        try:
            with self.env.cr.savepoint():   # si algo falla en una lista, la base queda bien para las demás
                lista = lista.with_company(lista.company_id or principal)
                moneda = lista.currency_id or principal.currency_id
                precio = lista._get_product_price(producto, 1.0, uom=producto.uom_id)
                empresas = principal | principal.parent_ids if "parent_ids" in principal._fields else principal
                impuestos = producto.taxes_id.filtered(lambda t: t.company_id in empresas)
                if impuestos:
                    calculo = impuestos.compute_all(precio, currency=moneda, quantity=1.0, product=producto)
                    sin, con = calculo["total_excluded"], calculo["total_included"]
                else:
                    sin = con = moneda.round(precio)
            return {"lista": lista.name, "texto": formatLang(self.env, con, currency_obj=moneda), "iva": etiqueta_iva(sin, con)}
        except Exception:  # noqa: BLE001 — una lista rara no debe tumbar toda la verificación
            _logger.exception("rdl_verificar_precio: no se pudo calcular la lista %s para el producto %s", lista.id, producto.id)
            return {"lista": lista.name, "falta": MSG_LISTA_FALLO}
