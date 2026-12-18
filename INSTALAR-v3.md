# Actualizar rdl_verificar_precio a 18.0.1.0.2 (Odoo 18) · v3

Zip: `dist/rdl_verificar_precio-18.0.1.0.2.zip`. **Se ACTUALIZA** (la 1.0.1 ya está instalada en pruebas).

Esta v3 no reemplaza a `INSTALAR-v2.md` (la instalación y todas sus pruebas). Aquí solo va el paso de la 1.0.1 a la 1.0.2.

**Qué cambia** (Charly, 2026-12-18: «ya lo instalé en pruebas y funciona perfecto, solo el ícono casi no se ve»):
- El ícono de etiqueta de la barra de arriba ahora usa el mismo formato que los íconos de mensajes y actividades: **blanco**, del mismo tamaño y con el mismo espacio.
- Lo demás queda igual.

## Antes
- La carpeta `Desktop/ModulosCompradosOdoo/rdl_verificar_precio` ya trae la 1.0.2. Haz tu git add, commit y push, y que el servidor baje la versión nueva de GitHub, como siempre.
- **No cambia Python**, solo el dibujo del ícono (un archivo XML de la pantalla). **No hace falta reiniciar Odoo.**
- **«Modo prueba»** en la pestaña CFDI de las 3 empresas de pruebas, como siempre.

## 1. Pasos, primero en PRUEBAS (`odoo18_database_pruebas`)
1. Que el servidor tenga el código nuevo (desde GitHub).
2. Apps → **Actualizar lista de aplicaciones** → «Verificar precio (barra de arriba)» → **Actualizar**. Revisa que diga la versión **18.0.1.0.2**.
3. **Recarga la página** sin caché: Ctrl+Shift+R en Windows, Cmd+Shift+R en Mac.

## 2. Qué revisar
- El ícono de **etiqueta** se ve **blanco**, igual que los de mensajes y actividades: mismo tamaño y separación. Al pasar el ratón dice «Verificar precio».
- Al darle clic **sigue abriendo la ventana**. Verifica un producto y ciérrala con Esc.
- Si todavía se ve gris después de recargar sin caché, mándame una captura.

## 3. Después en PRODUCCIÓN (`odoo18_database`)
Cuando toque instalarlo allá, se instala directo la 1.0.2 con `INSTALAR-v2.md`: primero `rdl_pos_verificar_precio`, respaldo de la base, instalar y recargar.

## Regresar
- A la 1.0.1: deja el módulo en la 1.0.1 (zip `rdl_verificar_precio-18.0.1.0.1.zip`), Actualiza y recarga. Solo vuelve el ícono gris.
- Respaldo de la 1.0.1 de la carpeta de Charly: `odoo-modulos/respaldos/rdl_verificar_precio/20261218T190551Z/`.
