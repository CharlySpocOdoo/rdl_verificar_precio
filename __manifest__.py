{
    "name": "Verificar precio (barra de arriba)",
    "summary": "Ícono «Verificar precio» en la barra de arriba de Odoo: con el código de barras o el SKU muestra el precio de todas las "
               "listas activas y las existencias por almacén de cada empresa palomeada, sin tocar la pantalla de atrás.",
    "version": "18.0.1.0.2",
    "category": "Sales/Sales",
    "author": "Rosa de Lima Cosméticos",
    "license": "LGPL-3",
    "depends": ["rdl_pos_verificar_precio"],
    "data": [],
    "assets": {
        "web.assets_backend": [
            "rdl_verificar_precio/static/src/**/*",
        ],
    },
    "installable": True,
    "application": False,
}
