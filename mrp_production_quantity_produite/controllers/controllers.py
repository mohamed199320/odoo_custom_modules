# -*- coding: utf-8 -*-
from odoo import http

# class MrpProductionQuantityProduite(http.Controller):
#     @http.route('/mrp_production_quantity_produite/mrp_production_quantity_produite/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/mrp_production_quantity_produite/mrp_production_quantity_produite/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('mrp_production_quantity_produite.listing', {
#             'root': '/mrp_production_quantity_produite/mrp_production_quantity_produite',
#             'objects': http.request.env['mrp_production_quantity_produite.mrp_production_quantity_produite'].search([]),
#         })

#     @http.route('/mrp_production_quantity_produite/mrp_production_quantity_produite/objects/<model("mrp_production_quantity_produite.mrp_production_quantity_produite"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('mrp_production_quantity_produite.object', {
#             'object': obj
#         })