# -*- coding: utf-8 -*-
from odoo import http

# class MrpRoutePaper(http.Controller):
#     @http.route('/mrp_route_paper/mrp_route_paper/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/mrp_route_paper/mrp_route_paper/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('mrp_route_paper.listing', {
#             'root': '/mrp_route_paper/mrp_route_paper',
#             'objects': http.request.env['mrp_route_paper.mrp_route_paper'].search([]),
#         })

#     @http.route('/mrp_route_paper/mrp_route_paper/objects/<model("mrp_route_paper.mrp_route_paper"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('mrp_route_paper.object', {
#             'object': obj
#         })