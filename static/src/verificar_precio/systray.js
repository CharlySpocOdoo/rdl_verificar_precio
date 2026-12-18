/** @odoo-module */
/**
 * Ícono «Verificar precio» en la barra de arriba de Odoo (registro «systray», el mismo que usan los íconos de web y mail).
 * Charly, 2026-12-18: «sí, con el ícono en la barra de arriba».
 * Solo los usuarios internos cargan esta parte de Odoo; el servidor lo vuelve a revisar.
 */
import { Component } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { RdlVerificarPrecioBarraDialog } from "@rdl_verificar_precio/verificar_precio/verificar_precio_dialog";

export class RdlVerificarPrecioSystray extends Component {
    static template = "rdl_verificar_precio.Systray";
    static props = {};

    setup() {
        this.dialog = useService("dialog");
    }

    abrir() {
        this.dialog.add(RdlVerificarPrecioBarraDialog, {});
    }
}

registry.category("systray").add("rdl_verificar_precio.Systray", { Component: RdlVerificarPrecioSystray }, { sequence: 30 });
