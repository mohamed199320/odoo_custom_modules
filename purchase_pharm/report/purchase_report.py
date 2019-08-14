# -*- coding: utf-8 -*-
from odoo import fields, models, api
from odoo import tools


class PurchaseReportPharm(models.Model):
    _name = "pharm.purchase.report"
    _auto = False

    purchase_id = fields.Many2one('purchase.order', 'Purchase order', readonly=True)
    picking_id = fields.Many2one('stock.picking', 'Delivery', readonly=True)
    partner_id = fields.Many2one('res.partner', 'Partner', readonly=True)
    country_id = fields.Many2one('res.country', 'Partner Country', readonly=True)
    date_order = fields.Datetime('Order Date', readonly=True)
    date_receipt = fields.Date('Date Receipt', readonly=True)
    delay_delivery = fields.Float('Delivery delay', digits=(16, 2), readonly=True)
    price_total = fields.Float('Total Price', readonly=True)

    purchase_value = fields.Float('Purchase Value', readonly=True)
    receipt_value = fields.Float('Receipt Value', readonly=True)
    products_count = fields.Integer('Products count', readonly=True)
    state = fields.Selection([
        ('draft', 'Draft RFQ'),
        ('sent', 'RFQ Sent'),
        ('to approve', 'To Approve'),
        ('purchase', 'Purchase Order'),
        ('done', 'Done'),
        ('cancel', 'Cancelled')
    ], 'Order Status', readonly=True)

    @api.model_cr
    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        query = "CREATE or REPLACE VIEW %s as (%s FROM ( %s ) %s)" \
                % (self._table, self._select(), self._from(), self._group_by())
        self.env.cr.execute("CREATE SEQUENCE IF NOT EXISTS purchase_report_seq")
        self.env.cr.execute("ALTER SEQUENCE purchase_report_seq RESTART")
        self.env.cr.execute(query)

    def _select(self):
        return """
                SELECT
                    nextval('purchase_report_seq') as id,
                    po.id as purchase_id,
                    pick.id as picking_id,
                    par.id as partner_id,
                    par.country_id as country_id,
                    po.state as state,
                    po.date_order as date_order,
                    pick.date_done as date_receipt,
                    po.amount_total as price_total,
                    (extract(epoch from age(pick.date_done,po.date_order))/(24*60*60))::decimal(16,2) as delay_delivery,
                    (SELECT count(*) FROM purchase_order_line pol WHERE pol.order_id = po.id) as products_count,
                    (SELECT sum(pol.product_qty * pol.price_unit) FROM purchase_order_line pol WHERE pol.order_id = po.id) as purchase_value,
                    (SELECT sum(pol.qty_received * pol.price_unit) FROM purchase_order_line pol WHERE pol.order_id = po.id) as receipt_value
        """

    def _from(self):
        return """
                purchase_order po
                join res_partner par on (po.partner_id = par.id)
                left join stock_picking pick on (pick.purchase_id = po.id)
        """

    def _group_by(self):
        return """
            GROUP BY
                po.id,
                pick.id,
                par.id,
                par.country_id,
                po.state,
                po.date_order,
                pick.date_done,
                po.amount_total
        """
