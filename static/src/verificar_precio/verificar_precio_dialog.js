/** @odoo-module */
/**
 * Ventana «Verificar precio» del ícono de la barra de arriba (rdl_verificar_precio). Es la misma idea que la del PdV
 * (rdl_pos_verificar_precio), que no se cambia.
 *
 * Con la ventana abierta, NINGUNA tecla llega a la pantalla de atrás (atajos, lector de códigos de barras de Odoo, un traslado abierto):
 * - escuchamos las teclas en window en la fase de CAPTURA y paramos su propagación; el servicio «barcode» escucha en document.body y los
 *   atajos en window al final, así que no las ven;
 * - lo que se teclea o escanea va siempre a nuestro campo: si el foco se fue a otro lado, la tecla se escribe en el campo.
 * Solo LEE del servidor. Al cerrarla, el usuario sigue donde estaba.
 */
import { Component, onMounted, onWillUnmount, useRef, useState } from "@odoo/owl";
import { Dialog } from "@web/core/dialog/dialog";
import { useService } from "@web/core/utils/hooks";
import { ConnectionLostError, RPCError } from "@web/core/network/rpc";

const SIN_CONEXION = "Sin conexión: no se puede verificar";

export class RdlVerificarPrecioBarraDialog extends Component {
    static template = "rdl_verificar_precio.VerificarPrecioDialog";
    static components = { Dialog };
    static props = {
        close: Function,
    };

    setup() {
        this.orm = useService("orm");
        this.campo = useRef("codigo");
        this.state = useState({ codigo: "", buscando: false, error: "", resultado: null });
        this.onTecla = this.onTecla.bind(this);
        onMounted(() => {
            window.addEventListener("keydown", this.onTecla, true);
            this.enfocar();
        });
        onWillUnmount(() => window.removeEventListener("keydown", this.onTecla, true));
    }

    enfocar() {
        this.campo.el?.focus();
    }

    onTecla(ev) {
        // Nada sigue hacia la pantalla de atrás: se queda en esta ventana.
        ev.stopPropagation();
        if (ev.key === "Escape") {
            ev.preventDefault();
            this.cerrar();
            return;
        }
        if (ev.key === "Enter") {
            ev.preventDefault();
            this.verificar();
            return;
        }
        const campo = this.campo.el;
        if (campo && ev.target !== campo) {
            if (ev.key && ev.key.length === 1 && !ev.ctrlKey && !ev.metaKey && !ev.altKey) {
                // El foco estaba en otro lado: la tecla se escribe en el campo para no perder el primer número del código.
                ev.preventDefault();
                this.state.codigo += ev.key;
            }
            campo.focus();
        }
    }

    async verificar() {
        if (this.state.buscando) {
            return;
        }
        const codigo = (this.state.codigo || "").trim();
        if (!codigo) {
            this.enfocar();
            return;
        }
        this.state.codigo = "";
        this.state.error = "";
        this.state.resultado = null;
        if (navigator.onLine === false) {
            this.state.error = SIN_CONEXION;
            this.enfocar();
            return;
        }
        this.state.buscando = true;
        try {
            this.state.resultado = await this.orm.call("rdl.verificar.precio", "rdl_verificar", [codigo]);
        } catch (error) {
            if (error instanceof ConnectionLostError) {
                this.state.error = SIN_CONEXION;
            } else if (error instanceof RPCError) {
                this.state.error = error.data?.message || error.message || "No se pudo verificar.";
            } else {
                this.state.error = "No se pudo verificar.";
            }
        } finally {
            this.state.buscando = false;
            this.enfocar();
        }
    }

    cerrar() {
        this.props.close();
    }
}
