from odoo import models, fields


class PurchasePricelistItem(models.Model):
    _name = 'purchase.pricelist.item'
    _description = 'Vendor Pricelist Rule'

    pricelist_id = fields.Many2one(
        'purchase.pricelist',
        required=True,
        ondelete='cascade'
    )

    applied_on = fields.Selection([
        ('product', 'Product'),
        ('category', 'Category'),
        ('all', 'All Products')
    ], default='product', required=True)

    product_id = fields.Many2one('product.product')
    categ_id = fields.Many2one('product.category')

    min_quantity = fields.Float(default=0.0)

    price_type = fields.Selection([
        ('fixed', 'Fixed Price'),
        ('discount', 'Discount'),
    ], default='fixed', required=True)

    fixed_price = fields.Float()

    discount = fields.Float(string="Discount %")

    date_start = fields.Date()
    date_end = fields.Date()