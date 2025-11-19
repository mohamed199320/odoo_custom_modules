# -*- coding: utf-8 -*-
from odoo import http

# class StockPickingReportReception(http.Controller):
#     @http.route('/picking_reception/picking_reception/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/picking_reception/picking_reception/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('stock_picking_report_reception.listing', {
#             'root': '/picking_reception/picking_reception',
#             'objects': http.request.env['picking_reception.picking_reception'].search([]),
#         })

#     @http.route('/picking_reception/picking_reception/objects/<model("picking_reception.picking_reception"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('stock_picking_report_reception.object', {
#             'object': obj
#         })