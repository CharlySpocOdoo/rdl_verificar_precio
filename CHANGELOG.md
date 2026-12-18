# CHANGELOG — rdl_verificar_precio

## 18.0.1.0.2 (2026-12-18)

**Lo pidió Charly** tras instalar la 1.0.1 en pruebas (chat del Coordinador de Odoo, 2026-12-18): «ya lo instalé en pruebas y funciona perfecto, solo el ícono casi no se ve». La etiqueta salía gris oscuro sobre la barra morada; los íconos de mensajes y actividades salen blancos.

**Cambio:** solo `static/src/verificar_precio/systray.xml`.
- El botón ahora usa el mismo marcado que los íconos de la barra (visto en el código de la 17): clase `o_nav_entry` con `border-0`, como `web.BurgerMenu`. La barra le da a `.o_main_navbar .o_nav_entry` el color, el tamaño y el espaciado de los demás íconos.
- Se quitaron `btn`, `btn-link` y `text-reset`, que lo dejaban gris oscuro, y el espaciado propio (`px-3 py-1`).
- El ícono sigue siendo `fa fa-lg fa-tag`, del mismo tamaño que el de actividades (`fa fa-lg fa-clock-o`).
- Lo demás queda igual. No hay cambio de Python: se Actualiza sin reiniciar (`INSTALAR-v3.md`).

**Respaldo de la 1.0.1** de la carpeta de Charly: `odoo-modulos/respaldos/rdl_verificar_precio/20261218T190551Z/`.

## 18.0.1.0.1 (2026-12-18)

**Lo pidió Charly** (chat del Coordinador de Odoo, 2026-12-18): «sí, que salgan todas las empresas palomeadas y que también salgan todas las listas de precios activas para las empresas palomeadas». La 1.0.0 no se llegó a instalar.

**Cambios:**
- **Empresas:** las PALOMEADAS en el selector de arriba (`self.env.companies`), en el orden del selector (el de `res.company`: sequence, nombre). Todas deben ser permitidas del usuario.
- **Búsqueda:** productos activos de cualquiera de esas empresas o sin empresa (los métodos del PdV, una empresa a la vez y juntando el resultado). Si hay más de uno, lo dice y no adivina.
- **Existencias** agrupadas por empresa: nombre, sus almacenes activos uno por renglón, subtotal de la empresa y, al final, «Total general». Con una sola empresa palomeada, solo esa con su «Total».
- **Precios:** TODAS las listas activas de las empresas palomeadas o sin empresa, en el orden de las listas (sequence, nombre), sin repetir, cada una con su nombre y el precio de 1 pieza en su moneda.
  - Impuestos del producto en la empresa principal (`self.env.company`), sin posición fiscal; «con IVA» o «sin IVA».
  - Cada lista se calcula con su propia empresa o, si no tiene, con la principal. Si una lista no tiene regla para el producto, sale el precio que da Odoo (normalmente el de la ficha).
  - Si una lista falla al calcular, esa dice «no se pudo calcular» y las demás salen igual (cada una en su savepoint).
  - Si no hay ninguna lista: «No hay listas de precios activas para las empresas palomeadas.».
- **Se quitaron** los ajustes «Lista de menudeo/mayoreo (verificador)» de Ajustes generales, su vista, sus parámetros y el `uninstall_hook` que los borraba (ya no hay nada que borrar). Ya no depende de `base_setup`.
- La ventana dice «Empresas: …» con todas las palomeadas.
- `rdl_pos_verificar_precio` sigue sin tocarse.

**Pruebas locales:** `odoo-modulos/rdl_verificar_precio-pruebas/test_reglas-v2.py`, 11 OK con `python3 -I -B`.

**Respaldo de la 1.0.0** de la carpeta de Charly: `odoo-modulos/respaldos/rdl_verificar_precio/20261218T184422Z/`.

## 18.0.1.0.0 (2026-12-18)

**Lo pidió Charly** (chat del Coordinador de Odoo, 2026-12-18): «¿podemos tener este verificador de precios fuera de los puntos de venta para que los usuarios de Odoo lo puedan abrir en todo momento…?». Ante el ícono o una app en el menú: «sí, con el ícono en la barra de arriba».

**Qué trae:**
- **Ícono «Verificar precio»** (una etiqueta) en la barra de arriba de Odoo, registro `systray`, el mismo que usan los íconos de web y mail. Lo ven los usuarios internos (solo ellos cargan esa parte de Odoo).
- **Ventana** encima de la pantalla actual, igual que la del PdV: campo enfocado, escanear o escribir el SKU y Enter, uno tras otro; Cerrar o Esc. Al cerrar, el usuario sigue donde estaba.
  - Con la ventana abierta las teclas no llegan a la pantalla de atrás (atajos, lector de códigos de barras, un traslado abierto): se escuchan en `window` en fase de captura y se para su propagación.
- **Servidor** (`rdl.verificar.precio`, modelo abstracto, método `rdl_verificar`, solo lectura):
  - solo usuarios internos (`base.group_user`);
  - empresa = la elegida arriba a la derecha (`self.env.company`), revisando que sea de sus empresas permitidas;
  - reutiliza SIN cambiarlo `rdl_pos_verificar_precio`: sus reglas y sus métodos `_rdl_por_codigo_barras`, `_rdl_por_sku` y `_rdl_existencias` de `pos.config`, que no dependen de un PdV;
  - precio de 1 pieza con los impuestos del producto en esa empresa, sin posición fiscal; «con IVA» o «sin IVA»;
  - existencias a la mano por almacén de esa empresa y el total;
  - lee con sudo y regresa solo empresa, nombre, SKU, unidad, los dos precios y las existencias.
- **Ajustes generales:** «Lista de menudeo (verificador)» y «Lista de mayoreo (verificador)», una vez para todos (`ir.config_parameter` `rdl_verificar_precio.lista_menudeo_id` y `…lista_mayoreo_id`). Si faltan: «falta configurar la lista de …». Las de cada PdV quedan como están.
- **Sin conexión:** «Sin conexión: no se puede verificar».
- Al desinstalar se borran sus dos parámetros (`uninstall_hook`).

**Pruebas locales:** `odoo-modulos/rdl_verificar_precio-pruebas/test_reglas.py`, 6 OK con `python3 -I -B`. Revisan también que lo que se toma de `rdl_pos_verificar_precio` exista.

**sha256:** en el mensaje de entrega al Coordinador y en `odoo-modulos/NOTAS.md`.
