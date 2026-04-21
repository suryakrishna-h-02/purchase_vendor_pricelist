{
    "name": "Purchase Vendor Pricelist Native",
    "version": "1.0",
    "depends": ["purchase", "sale_management", "contacts"],
    "data": [
        "security/ir.model.access.csv",
        "views/purchase_pricelist_views.xml",
        "views/purchase_order_views.xml",
    ],
    "installable": True,
    "application": False,
}
