# -*- coding: utf-8 -*-
from odoo import http

# class InheritLotProduction(http.Controller):
#     @http.route('/inherit_lot_production/inherit_lot_production/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/inherit_lot_production/inherit_lot_production/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('inherit_lot_production.listing', {
#             'root': '/inherit_lot_production/inherit_lot_production',
#             'objects': http.request.env['inherit_lot_production.inherit_lot_production'].search([]),
#         })

#     @http.route('/inherit_lot_production/inherit_lot_production/objects/<model("inherit_lot_production.inherit_lot_production"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('inherit_lot_production.object', {
#             'object': obj
#         })