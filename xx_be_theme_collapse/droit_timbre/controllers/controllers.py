# -*- coding: utf-8 -*-
from odoo import http

# class DroitTimbre(http.Controller):
#     @http.route('/droit_timbre/droit_timbre/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/droit_timbre/droit_timbre/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('droit_timbre.listing', {
#             'root': '/droit_timbre/droit_timbre',
#             'objects': http.request.env['droit_timbre.droit_timbre'].search([]),
#         })

#     @http.route('/droit_timbre/droit_timbre/objects/<model("droit_timbre.droit_timbre"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('droit_timbre.object', {
#             'object': obj
#         })