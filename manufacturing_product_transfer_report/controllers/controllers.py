# -*- coding: utf-8 -*-
from odoo import http

# class ManufacturingProductTransferReport(http.Controller):
#     @http.route('/manufacturing_product_transfer_report/manufacturing_product_transfer_report/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/manufacturing_product_transfer_report/manufacturing_product_transfer_report/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('manufacturing_product_transfer_report.listing', {
#             'root': '/manufacturing_product_transfer_report/manufacturing_product_transfer_report',
#             'objects': http.request.env['manufacturing_product_transfer_report.manufacturing_product_transfer_report'].search([]),
#         })

#     @http.route('/manufacturing_product_transfer_report/manufacturing_product_transfer_report/objects/<model("manufacturing_product_transfer_report.manufacturing_product_transfer_report"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('manufacturing_product_transfer_report.object', {
#             'object': obj
#         })