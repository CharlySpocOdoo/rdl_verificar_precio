# Instalar rdl_verificar_precio 18.0.1.0.0 (Odoo 18)

Zip: `dist/rdl_verificar_precio-18.0.1.0.0.zip`. Es un **módulo nuevo**: se **instala**.

**Qué hace** (Charly, 2026-12-18):
- Un ícono de **etiqueta** en la barra de arriba de Odoo, junto a mensajes y actividades. Al pasar el ratón dice **«Verificar precio»**.
- Al darle clic abre una ventana **encima** de lo que tengas abierto, igual que la del PdV:
  - se **escanea** el código de barras o se **escribe el SKU** y Enter, uno tras otro;
  - se cierra con «Cerrar» o Esc, y sigues donde estabas.
- Muestra lo mismo que el PdV:
  - [SKU] y nombre;
  - precio de **Menudeo** y de **Mayoreo** de 1 pieza, «con IVA» o «sin IVA»;
  - existencias a la mano por almacén, y el total.
- **Empresa:** la que tienes elegida **arriba a la derecha**. Salen sus almacenes y los impuestos del producto en esa empresa.
- **Lo que se escanea con la ventana abierta NO cambia la pantalla de atrás** (por ejemplo, un traslado abierto).
- **No escribe nada en Odoo:** solo lee.

## Antes
- **Depende de `rdl_pos_verificar_precio`**, que ya está instalado en pruebas. No lo cambia: usa sus mismas reglas.
- La carpeta va copiada en `Desktop/ModulosCompradosOdoo/rdl_verificar_precio`, sin `__pycache__` ni `.git`, con el zip al lado. De ahí Charly crea su repositorio de GitHub.
- **«Modo prueba»** en la pestaña CFDI de las 3 empresas de la base de PRUEBAS: es copia de producción y SÍ puede timbrar. Revisa que siga marcado.
- **El código de Odoo 18 no está en la Mac.**
  - Ajustes generales: en el mismo lugar que `rdl_permiso_crear` y `rdl_factura_whatsapp`, ya instalados en tu Odoo 18.
  - Ventana: con las mismas piezas que la del PdV, que ya funciona en pruebas.
  - Ícono de la barra de arriba: es el mismo registro («systray») que usan los íconos de mensajes, actividades y empresas. Lo revisé en el código de Odoo 17. **La prueba 2.2 confirma que aparece.**

## 1. Subirlo al servidor
Igual que los otros módulos `rdl_`: la carpeta `rdl_verificar_precio`.

**No hace falta reiniciar Odoo** por ser un módulo NUEVO (visto en el código de Odoo 17; en la 18 no lo he visto). Después de instalar, **recarga la página** del navegador para que salga el ícono.

## 2. En PRUEBAS (`odoo18_database_pruebas`)

### 2.1 Instalar y configurar
1. Apps → **Actualizar lista de aplicaciones** → «Verificar precio (barra de arriba)» → **Instalar**.
2. **Ajustes** (los generales) → bloque **«Rosa de Lima · Verificador de precios»**:
   - **Lista de menudeo (verificador):** «Menudeo»;
   - **Lista de mayoreo (verificador):** «Mayoreo».
   - Guarda. Es una sola vez para todos. Ojo: que no queden cruzadas.
3. Recarga la página.

### 2.2 El ícono y la ventana desde Ventas
- En **Ventas**, con una cotización abierta: debe verse el ícono de etiqueta arriba. Al pasar el ratón dice «Verificar precio».
- Clic → escanea un producto: salen [SKU] y nombre, Menudeo, Mayoreo, «con IVA»/«sin IVA», existencias por almacén y Total.
- Cierra con Esc: sigues en la misma cotización, sin cambios.

### 2.3 Desde un traslado de Inventario abierto (la más importante)
1. Abre un traslado en borrador o listo, por ejemplo una salida LOGIS/OUT que se revisa por escaneo. Fíjate en sus líneas y cantidades.
2. Abre «Verificar precio» y **escanea 3 productos**, entre ellos uno que esté en ese traslado.
3. Haz clic en el **texto** de la ventana (fuera del campo) y escanea otro: debe escribirse en el campo y verificarse.
4. Cierra la ventana. El traslado debe seguir **igual**: mismas líneas, mismas cantidades y mismo «Contado», sin escaneos contados. **Si cambió algo, avísame y no lo pases a producción.**
5. Ya cerrada, escanea en el traslado como siempre: funciona normal.

### 2.4 Precios iguales a los de las listas
- Para 2 o 3 productos, compara con **Ventas → Productos → Listas de precios** («Menudeo» y «Mayoreo»), precio de 1 pieza.
- Si el producto lleva IVA, el precio de la ventana es **con IVA**, el que pagaría el cliente. Si no lleva impuesto, dice «sin IVA».
- Debe coincidir con lo que muestra el verificador del PdV para el mismo producto, en la misma empresa.

### 2.5 Existencias cambiando la empresa de arriba
- Verifica un producto con existencias en Logística. Luego cambia arriba a la derecha a otra empresa (Renato o Arios) y verifícalo otra vez.
- Deben salir los **almacenes de esa empresa** y sus existencias, y en «Empresa:» su nombre.

### 2.6 Un usuario sin permisos de Inventario ni de Ventas
- Entra con un usuario interno que **no** tenga Inventario ni Ventas, por ejemplo solo Contactos o Conversaciones.
- Debe ver el ícono, y al verificar deben salir precios y existencias sin error de permisos.

### 2.7 Listas sin configurar
- En Ajustes, borra la «Lista de mayoreo (verificador)» y guarda.
- Al verificar, en Mayoreo debe decir «falta configurar la lista de mayoreo». Vuelve a ponerla.
- (Opcional) Sin internet, debe decir «Sin conexión: no se puede verificar».

### 2.8 Desinstalar en pruebas
- Apps → «Verificar precio (barra de arriba)» → Desinstalar. No debe dar error.
- Al recargar, el ícono ya no sale. El verificador del PdV sigue funcionando.
- Se borran solo las dos listas elegidas en Ajustes generales.

## 3. Después en PRODUCCIÓN (`odoo18_database`)
1. Primero debe estar instalado `rdl_pos_verificar_precio` en producción.
2. Respaldo de la base antes, como siempre.
3. Instalar (sin reiniciar), poner las dos listas en Ajustes generales y recargar.
4. Repite la 2.3 con un traslado de prueba.

## Regresar o desinstalar
Apps → Desinstalar. No guarda datos, salvo las dos listas de Ajustes generales, que se borran al desinstalar. No toca precios, existencias ni traslados.
