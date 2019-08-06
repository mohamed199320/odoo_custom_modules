from odoo import models, api, fields, _


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    reserved_line_ids = fields.One2many('stock.quant.reserved.line', 'quant_id', string='Reserved lines')

    @api.model
    def _update_reserved_quantity(self, product_id, location_id, quantity, lot_id=None, package_id=None, owner_id=None,
                                  strict=False):
        reserved_quants = super(StockQuant, self)._update_reserved_quantity(
            product_id=product_id,
            location_id=location_id,
            quantity=quantity,
            lot_id=lot_id,
            package_id=package_id,
            owner_id=owner_id,
            strict=strict,
        )
        context = self.env.context
        if context.get('track_quants'):
            reserved_line_obj = self.env['stock.quant.reserved.line'].sudo()
            for quant, qty in reserved_quants:
                if quantity > 0:
                    reserved_line_obj.create({
                        'res_model': context.get('tracking_values')[0].get('res_model'),
                        'res_id': context.get('tracking_values')[0].get('res_id'),
                        'quantity': qty,
                        'quant_id': quant.id,
                    })
                else:
                    try:
                        reserved_line_obj.search([
                            ('quant_id', '=', quant.id),
                            ('res_model', '=', context.get('tracking_values')[0].get('res_model')),
                            ('res_id', '=', context.get('tracking_values')[0].get('res_id')),
                        ]).unlink()
                    except:
                        reserved_line_obj.search([
                            ('quant_id', '=', quant.id),
                            ('res_model', '=', context.get('tracking_values')[0].get('res_model')),
                            ('res_id', '=', context.get('tracking_values')[0].get('res_id').id),
                        ]).unlink()
        return reserved_quants


class StockQuantReservedLine(models.Model):
    _name = 'stock.quant.reserved.line'

    res_model = fields.Char('Res Model')
    res_id = fields.Integer('Res ID')
    quantity = fields.Float('Reserved Quantity')
    quant_id = fields.Many2one('stock.quant', 'Quant')
    name = fields.Char('Name', compute='compute_name')

    @api.depends('res_model', 'res_id')
    def compute_name(self):
        for line in self:
            if line.res_id and line.res_model:
                try:
                    obj = self.env[str(line.res_model)].search([
                        ('id', '=', int(line.res_id))
                    ])
                    line.name = obj.name
                except Exception:
                    line.name = _('UNKNOWN')
