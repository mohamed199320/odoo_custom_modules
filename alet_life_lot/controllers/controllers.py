# -*- coding: utf-8 -*-
from odoo import http

# class AletLifeLot(http.Controller):
#     @http.route('/alet_life_lot/alet_life_lot/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/alet_life_lot/alet_life_lot/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('alet_life_lot.listing', {
#             'root': '/alet_life_lot/alet_life_lot',
#             'objects': http.request.env['alet_life_lot.alet_life_lot'].search([]),
#         })

#     @http.route('/alet_life_lot/alet_life_lot/objects/<model("alet_life_lot.alet_life_lot"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('alet_life_lot.object', {
#             'object': obj
#         })