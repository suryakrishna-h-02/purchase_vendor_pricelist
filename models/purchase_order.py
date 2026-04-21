from odoo import models, fields, api


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    vendor_pricelist_id = fields.Many2one(
        'purchase.pricelist',
        string='Pricelist'
    )

    @api.onchange('partner_id')
    def _onchange_partner_pricelist(self):
        for rec in self:
            rec.vendor_pricelist_id = False

            if not rec.partner_id:
                continue

            pricelist = self.env['purchase.pricelist'].search([
                ('partner_id', '=', rec.partner_id.id)
            ], limit=1)

            rec.vendor_pricelist_id = pricelist.id if pricelist else False


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    @api.onchange('product_id', 'product_qty')
    def _onchange_vendor_pricelist(self):
        for line in self:

            if not line.product_id:
                continue

            if not line.order_id.vendor_pricelist_id:
                continue

            rule = self.env['purchase.pricelist.item'].search([
                ('pricelist_id', '=', line.order_id.vendor_pricelist_id.id),
                ('product_id', '=', line.product_id.id),
                ('min_quantity', '<=', line.product_qty),
            ], order='min_quantity desc', limit=1)

            if not rule:
                continue

            base_price = line.product_id.standard_price

            if rule.price_type == 'fixed':
                line.price_unit = rule.fixed_price

            elif rule.price_type == 'discount':
                line.price_unit = base_price - (
                    base_price * rule.discount / 100
                )