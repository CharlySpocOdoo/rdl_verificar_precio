# Instalar rdl_verificar_precio 18.0.1.0.1 (Odoo 18) · v2

Zip: `dist/rdl_verificar_precio-18.0.1.0.1.zip`. Es un **módulo nuevo**: se **instala**.

**Esta v2 reemplaza a `INSTALAR.md`** (era de la 1.0.0, que no se instala). Ya no hay listas que elegir en Ajustes generales.

**Qué hace** (Charly, 2026-12-18):
- Un ícono de **etiqueta** en la barra de arriba de Odoo, junto a mensajes y actividades. Al pasar el ratón dice **«Verificar precio»**.
- Al darle clic abre una ventana **encima** de lo que tengas abierto:
  - se **escanea** el código de barras o se **escribe el SKU** y Enter, uno tras otro;
  - se cierra con «Cerrar» o Esc, y sigues donde estabas.
- **Empresas:** todas las que tengas **palomeadas** arriba a la derecha. La ventana dice cuáles («Empresas: …»).
- Muestra:
  - [SKU] y nombre;
  - el precio de 1 pieza en **TODAS las listas de precios activas** de esas empresas o sin empresa, cada una con su nombre, en su moneda, «con IVA» o «sin IVA». Usa los impuestos del producto en la empresa principal (la de arriba).
  - **existencias por empresa:** el nombre de la empresa, sus almacenes con lo que hay «a la mano» y su subtotal. Al final, el **Total general**. Con una sola empresa palomeada, sale solo esa con su total.
- **Lo que se escanea con la ventana abierta NO cambia la pantalla de atrás** (por ejemplo, un traslado abierto).
- **No escribe nada en Odoo:** solo lee.

## Antes
- **Depende de `rdl_pos_verificar_precio`**, que ya está instalado en pruebas. No lo cambia: usa sus mismas reglas.
- La carpeta `Desktop/ModulosCompradosOdoo/rdl_verificar_precio` ya trae la 1.0.1. Se quitaron sus archivos de ajustes de la 1.0.0. Lleva el zip al lado. De ahí Charly crea su repositorio de GitHub.
- **«Modo prueba»** en la pestaña CFDI de las 3 empresas de la base de PRUEBAS: es copia de producción y SÍ puede timbrar. Revisa que siga marcado.
- **El código de Odoo 18 no está en la Mac.**
  - Ventana: con las mismas piezas que la del PdV, que ya funciona en pruebas.
  - Ícono de la barra de arriba: es el mismo registro («systray») que usan los íconos de mensajes, actividades y empresas. Lo revisé en el código de Odoo 17. **La prueba 2.2 confirma que aparece.**

## 1. Subirlo al servidor
Igual que los otros módulos `rdl_`: la carpeta `rdl_verificar_precio`.

**No hace falta reiniciar Odoo** por ser un módulo NUEVO (visto en el código de Odoo 17; en la 18 no lo he visto). Después de instalar, **recarga la página** para que salga el ícono.

## 2. En PRUEBAS (`odoo18_database_pruebas`)

### 2.1 Instalar
Apps → **Actualizar lista de aplicaciones** → «Verificar precio (barra de arriba)» → **Instalar**. Versión 18.0.1.0.1. Recarga la página. No hay nada que configurar.

### 2.2 El ícono y la ventana desde Ventas
- En **Ventas**, con una cotización abierta: debe verse el ícono de etiqueta arriba. Al pasar el ratón dice «Verificar precio».
- Clic → escanea un producto. Deben salir:
  - [SKU] y nombre, y «Empresas: …»;
  - una fila por cada lista activa;
  - las existencias por empresa.
- Cierra con Esc: sigues en la misma cotización, sin cambios.

### 2.3 Desde un traslado de Inventario abierto (la más importante)
1. Abre un traslado en borrador o listo, por ejemplo una salida LOGIS/OUT que se revisa por escaneo. Fíjate en sus líneas y cantidades.
2. Abre «Verificar precio» y **escanea 3 productos**, entre ellos uno que esté en ese traslado.
3. Haz clic en el **texto** de la ventana (fuera del campo) y escanea otro: debe escribirse en el campo y verificarse.
4. Cierra la ventana. El traslado debe seguir **igual**: mismas líneas, mismas cantidades y mismo «Contado», sin escaneos contados. **Si cambió algo, avísame y no lo pases a producción.**
5. Ya cerrada, escanea en el traslado como siempre: funciona normal.

### 2.4 Con 1 empresa palomeada y con las 3
- **Solo 1** (por ejemplo, Logística):
  - existencias: solo Logística, con sus almacenes y una fila «Total»;
  - precios: las listas sin empresa y las de Logística.
- **Las 3:** las tres empresas, en el orden del selector, cada una con sus almacenes y su «Subtotal …», y al final el «Total general».
  - Revisa una cantidad contra Inventario → «A la mano» de ese almacén.
  - El Total general debe ser la suma de los tres subtotales.

### 2.5 Las listas que salen y las que no
- **Precios iguales a los de las listas:** para 2 productos, compara con Ventas → Productos → Listas de precios (1 pieza). Si el producto lleva IVA, el de la ventana es **con IVA**.
- **Lista archivada:** archiva una lista de prueba (o usa una que ya esté archivada). **No debe salir.** Vuelve a activarla y sale.
- **Lista de una empresa no palomeada:** con una lista que tenga empresa (por ejemplo, Arios) y solo Logística palomeada, **no debe salir**. Palomea Arios y ahora sí sale.
- El orden de las listas es el de la lista de precios (su secuencia y luego el nombre).

### 2.6 Un usuario sin permisos de Inventario ni de Ventas
- Entra con un usuario interno que **no** tenga Inventario ni Ventas, por ejemplo solo Contactos o Conversaciones.
- Debe ver el ícono, y al verificar deben salir precios y existencias sin error de permisos.

### 2.7 Otros
- Sin internet: debe decir «Sin conexión: no se puede verificar».
- Un código que no existe: «No hay ningún producto activo con el código de barras o SKU «…».».

### 2.8 Desinstalar en pruebas
- Apps → «Verificar precio (barra de arriba)» → Desinstalar. No debe dar error.
- Al recargar, el ícono ya no sale. El verificador del PdV sigue funcionando.
- No se pierde nada: el módulo no guarda datos.

## 3. Después en PRODUCCIÓN (`odoo18_database`)
1. Primero debe estar instalado `rdl_pos_verificar_precio` en producción.
2. Respaldo de la base antes, como siempre.
3. Instalar (sin reiniciar) y recargar.
4. Repite la 2.3 con un traslado de prueba.

## Regresar o desinstalar
Apps → Desinstalar. No guarda datos. No toca precios, existencias ni traslados.
