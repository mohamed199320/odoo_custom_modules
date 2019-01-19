# -*- coding: utf-8 -*-

from odoo import tools, models, fields, api


class ProductionMpReport(models.Model):
    _name = "production.mp.report"
    _description = "MP Production Analysis"
    _auto = False
    _rec_name = 'date'
    _order = 'date desc'

    date = fields.Date('Date', readonly=True)
    of = fields.Char('OF', readonly=True)
    lot_pf = fields.Char('PF Lot', readonly=True)
    product_pf_id = fields.Many2one('product.template', 'PF', readonly=True)
    product_id = fields.Many2one('product.product', 'MP', readonly=True)
    product_qty = fields.Float('Consumption', readonly=True)
    user_id = fields.Many2one('res.users', 'Responsible', readonly=True)
    product_qty2 = fields.Float('Production Gain', readonly=True)
    qty = fields.Float('Total', readonly=True)
    qty_lpf = fields.Float('PF Launching', readonly=True)
    qty_pf = fields.Float('PF Realisation', readonly=True)
    uom = fields.Many2one('uom.uom', 'UOM', readonly=True)
    price = fields.Float('Value', readonly=True)
    company_id = fields.Many2one('res.company', 'Company', readonly=True)
    state = fields.Selection(
        [
            ('confirmed', 'Confirmed'),
            ('planned', 'Planned'),
            ('progress', 'In Progress'),
            ('done', 'Done'),
            ('cancel', 'Cancelled')
        ],
        string='State',
        readonly=True
    )

    production_id = fields.Many2one('mrp.production', 'Production', readonly=True)

    @api.depends('production_id')
    def compute_mp_lots(self):
        for line in self:
            line.lot_ids = line.production_id.mapped('move_raw_ids.active_move_line_ids.lot_id')

    def _select(self):
        select_str = """
        SELECT
        min(m2.id) as id,
                    p.date_planned_finished::timestamp::date as date,
                    p.name as of,
                    p.lot_id as lot_pf,
                    p.product_qty as qty_lpf,
                    p.total as qty_pf,
                    t.id as product_pf_id,
                    m2.product_id as product_id,
                    p.state,
                    p.user_id as user_id,
                    p.id as production_id,
                    p.company_id as company_id,
                    p.product_uom_id as uom,
                    SUM(CASE
                        WHEN m2.state = 'done' THEN m2.product_qty
                    END) product_qty,
                    SUM(CASE
                        WHEN m2.state <> 'done' THEN m2.product_qty
                    END) product_qty2,
                    SUM(CASE
                         WHEN m2.state::text = ANY (ARRAY['done'::character varying::text])
                            THEN  m2.product_qty
                            ELSE -m2.product_qty
                        END) AS qty,
                    SUM(CASE
                         WHEN m2.state::text = ANY (ARRAY['done'::character varying::text])
                            THEN  m2.product_qty *  m2.price_unit
                            ELSE -m2.product_qty *  m2.price_unit
                        END) AS price

      FROM mrp_production p
         JOIN stock_move m2 on (m2.raw_material_production_id=p.id)
            JOIN stock_location sk on (sk.id=m2.location_dest_id)
               JOIN product_product pr on (pr.id=p.product_id)
                  JOIN product_template t on (t.id=pr.product_tmpl_id)
                     GROUP BY p.total, p.lot_id, p.date_planned_finished, p.name, t.id, m2.product_id, p.product_qty, p.ppa, p.state, p.user_id, p.company_id, p.product_uom_id,p.id

        """
        return select_str

    @api.model_cr
    def init(self):
        tools.drop_view_if_exists(self._cr, self._table)
        self._cr.execute(
            """CREATE or REPLACE VIEW %s as (
            %s
            )""" % (self._table, self._select())
        )
