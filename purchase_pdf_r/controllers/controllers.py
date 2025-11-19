# -*- coding: utf-8 -*-
from odoo import http

# class PurchasePdfR(http.Controller):
#     @http.route('/purchase_pdf_r/purchase_pdf_r/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/purchase_pdf_r/purchase_pdf_r/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('purchase_pdf_r.listing', {
#             'root': '/purchase_pdf_r/purchase_pdf_r',
#             'objects': http.request.env['purchase_pdf_r.purchase_pdf_r'].search([]),
#         })

#     @http.route('/purchase_pdf_r/purchase_pdf_r/objects/<model("purchase_pdf_r.purchase_pdf_r"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('purchase_pdf_r.object', {
#             'object': obj
#         })