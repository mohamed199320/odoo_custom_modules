# -*- coding: utf-8 -*-

from odoo import tools, models, fields, api


class ProductionPfReport(models.Model):
    _name = "production.pf.report"
    _description = "PF Production Analysis"
    _auto = False
    _rec_name = 'date'
    _order = 'date desc'

    of = fields.Char('OF', readonly=True)
    product_id = fields.Many2one('product.product', 'Product', readonly=True)
    product_qty = fields.Float('Planned Qty', readonly=True)
    real_produced_qty = fields.Float('Produced Qty', readonly=True)
    user_id = fields.Many2one('res.users', 'Responsible', readonly=True)
    lot_id = fields.Many2one('stock.production.lot', 'Lot', readonly=True)
    product_qty2 = fields.Float('Scraped Qty', readonly=True)
    date = fields.Date('Realisation Date', readonly=True)
    qty = fields.Float('Total', readonly=True)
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

    def _select(self):
        select_str = """
        SELECT
        min(m2.id) as id,
                    p.date_planned_finished::timestamp::date as date,
                    p.name as of,
                    m2.product_id as product_id,
                    p.state,
                    p.user_id as user_id,
                    p.lot_id as lot_id,
                    p.company_id as company_id,
                    p.real_produced_qty as real_produced_qty,
                    SUM(CASE
                        WHEN sk.usage = 'internal' THEN m2.product_qty
                    END) product_qty,
                    SUM(CASE
                        WHEN sk.usage <> 'internal' THEN m2.product_qty
                    END) product_qty2,
                    SUM(CASE
                         WHEN sk.usage::text = ANY (ARRAY['internal'::character varying::text])
                            THEN  m2.product_qty
                            ELSE -m2.product_qty
                        END) AS qty

      FROM mrp_production p
         JOIN stock_move m2 on (m2.production_id=p.id)
            JOIN stock_location sk on (sk.id=m2.location_dest_id)
                GROUP BY p.date_planned_finished, p.name, m2.product_id, p.product_qty, p.real_produced_qty, p.ppa, p.state, p.user_id, p.company_id, p.lot_id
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
