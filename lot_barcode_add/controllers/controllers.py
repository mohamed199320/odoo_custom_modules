# -*- coding: utf-8 -*-
# from odoo import http


# class LotBarcodeAdd(http.Controller):
#     @http.route('/lot_barcode_add/lot_barcode_add', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/lot_barcode_add/lot_barcode_add/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('lot_barcode_add.listing', {
#             'root': '/lot_barcode_add/lot_barcode_add',
#             'objects': http.request.env['lot_barcode_add.lot_barcode_add'].search([]),
#         })

#     @http.route('/lot_barcode_add/lot_barcode_add/objects/<model("lot_barcode_add.lot_barcode_add"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('lot_barcode_add.object', {
#             'object': obj
#         })
