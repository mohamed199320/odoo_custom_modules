# -*- coding: utf-8 -*-
from odoo import http

# class PickingTrack(http.Controller):
#     @http.route('/picking_track/picking_track/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/picking_track/picking_track/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('picking_track.listing', {
#             'root': '/picking_track/picking_track',
#             'objects': http.request.env['picking_track.picking_track'].search([]),
#         })

#     @http.route('/picking_track/picking_track/objects/<model("picking_track.picking_track"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('picking_track.object', {
#             'object': obj
#         })