# -*- coding: utf-8 -*-
from odoo import http

# class MrpProductionRoute(http.Controller):
#     @http.route('/mrp_production_route/mrp_production_route/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/mrp_production_route/mrp_production_route/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('mrp_production_route.listing', {
#             'root': '/mrp_production_route/mrp_production_route',
#             'objects': http.request.env['mrp_production_route.mrp_production_route'].search([]),
#         })

#     @http.route('/mrp_production_route/mrp_production_route/objects/<model("mrp_production_route.mrp_production_route"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('mrp_production_route.object', {
#             'object': obj
#         })