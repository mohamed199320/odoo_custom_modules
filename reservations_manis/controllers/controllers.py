# -*- coding: utf-8 -*-
from odoo import http

# class ReservationsManis(http.Controller):
#     @http.route('/reservations_manis/reservations_manis/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/reservations_manis/reservations_manis/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('reservations_manis.listing', {
#             'root': '/reservations_manis/reservations_manis',
#             'objects': http.request.env['reservations_manis.reservations_manis'].search([]),
#         })

#     @http.route('/reservations_manis/reservations_manis/objects/<model("reservations_manis.reservations_manis"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('reservations_manis.object', {
#             'object': obj
#         })