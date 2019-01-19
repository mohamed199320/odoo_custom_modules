from odoo import models, api


class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    def _get_quant_tracking_context(self):
        values = []
        if self.env.context.get('track_quants'):
            values = self.env.context.get('tracking_values')
        else:
            for line in self:
                values.append({
                    'res_model': 'mrp.production',
                    'res_id': line.id,
                })
        context = dict(self._context)
        context['track_quants'] = True
        context['tracking_values'] = values
        return context

    @api.multi
    def action_assign(self):
        return super(MrpProduction, self.with_context(self._get_quant_tracking_context())).action_assign()

    @api.multi
    def remove_quants_reserved_lines(self):
        for production in self.ids:
            self.env['stock.quant.reserved.line'].sudo().search(
                [('res_model', '=', 'mrp.production'), ('res_id', '=', production)]).unlink()

    @api.multi
    def action_cancel(self):
        self.remove_quants_reserved_lines()
        result = super(MrpProduction, self.with_context(self._get_quant_tracking_context())).action_cancel()
        return result

    @api.multi
    def button_unreserve(self):
        result = super(MrpProduction, self).button_unreserve()
        self.remove_quants_reserved_lines()
        return result
