from odoo import models


class StockMove(models.Model):
    _inherit = 'stock.move'

    def _update_reserved_quantity(self, need, available_quantity, location_id, lot_id=None, package_id=None,
                                  owner_id=None, strict=True):
        values = []
        if self.env.context.get('track_quants'):
            values = self.env.context.get('tracking_values')
        else:
            for line in self:
                if line.picking_id.sale_id:
                    values.append({
                        'res_model': 'sale.order',
                        'res_id': line.picking_id.sale_id.id
                    })
                elif line.production_id or line.picking_id.mrp_production_id:
                    values.append({
                        'res_model': 'mrp.production',
                        'res_id': line.production_id.id or line.picking_id.mrp_production_id.id
                    })
                else:
                    values.append({
                        'res_model': 'stock.picking' if line.picking_id else 'stock.move',
                        'res_id': line.picking_id.id or line.id,
                    })
        context = dict(self._context)
        context['track_quants'] = True
        context['tracking_values'] = values

        return super(StockMove, self.with_context(context))._update_reserved_quantity(
            need=need,
            available_quantity=available_quantity,
            location_id=location_id,
            lot_id=lot_id,
            package_id=package_id,
            owner_id=owner_id,
            strict=strict,
        )


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    def _get_quant_tracking_context(self):
        values = []
        if self.env.context.get('track_quants'):
            values = self.env.context.get('tracking_values')
        else:
            for line in self:
                if line.move_id.picking_id.sale_id:
                    values.append({
                        'res_model': 'sale.order',
                        'res_id': line.move_id.picking_id.sale_id.id
                    })
                elif line.production_id or line.picking_id.mrp_production_id:
                    values.append({
                        'res_model': 'mrp.production',
                        'res_id': line.production_id.id or line.picking_id.mrp_production_id.id
                    })
                else:
                    values.append({
                        'res_model': 'stock.picking' if line.move_id.picking_id else 'stock.move',
                        'res_id': line.move_id.picking_id.id or line.move_id.id,
                    })
        context = dict(self._context)
        context['track_quants'] = True
        context['tracking_values'] = values
        return context

    def write(self, vals):
        return super(StockMoveLine, self.with_context(self._get_quant_tracking_context())).write(vals)

    def unlink(self):
        return super(StockMoveLine, self.with_context(self._get_quant_tracking_context())).unlink()

    # def _action_done(self):
    #     return super(StockMoveLine, self.with_context(self._get_quant_tracking_context()))._action_done()
