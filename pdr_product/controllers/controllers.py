# -*- coding: utf-8 -*-
from odoo import http

# class PdrProduct(http.Controller):
#     @http.route('/pdr_product/pdr_product/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/pdr_product/pdr_product/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('pdr_product.listing', {
#             'root': '/pdr_product/pdr_product',
#             'objects': http.request.env['pdr_product.pdr_product'].search([]),
#         })

#     @http.route('/pdr_product/pdr_product/objects/<model("pdr_product.pdr_product"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('pdr_product.object', {
#             'object': obj
#         })