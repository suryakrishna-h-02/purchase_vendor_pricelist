from odoo import models, fields


class PurchasePricelist(models.Model):
    _name = 'purchase.pricelist'
    _description = 'Vendor Pricelist'
    _rec_name = 'name'

    name = fields.Char(required=True)

    partner_id = fields.Many2one(
        'res.partner',
        string='Vendor',
        required=True,
        domain="[('supplier_rank', '>', 0)]"
    )

    active = fields.Boolean(default=True)

    currency_id = fields.Many2one(
        'res.currency',
        required=True,
        default=lambda self: self.env.company.currency_id
    )

    company_id = fields.Many2one(
        'res.company',
        default=lambda self: self.env.company
    )

    item_ids = fields.One2many(
        'purchase.pricelist.item',
        'pricelist_id',
        string='Price Rules'
    )