# -*- coding: utf-8 -*-
from odoo import http

# class LineProduction(http.Controller):
#     @http.route('/line_production/line_production/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/line_production/line_production/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('line_production.listing', {
#             'root': '/line_production/line_production',
#             'objects': http.request.env['line_production.line_production'].search([]),
#         })

#     @http.route('/line_production/line_production/objects/<model("line_production.line_production"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('line_production.object', {
#             'object': obj
#         })