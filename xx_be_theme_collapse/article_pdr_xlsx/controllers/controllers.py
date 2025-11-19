# -*- coding: utf-8 -*-
from odoo import http

# class ArticlePdrXlsx(http.Controller):
#     @http.route('/article_pdr_xlsx/article_pdr_xlsx/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/article_pdr_xlsx/article_pdr_xlsx/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('article_pdr_xlsx.listing', {
#             'root': '/article_pdr_xlsx/article_pdr_xlsx',
#             'objects': http.request.env['article_pdr_xlsx.article_pdr_xlsx'].search([]),
#         })

#     @http.route('/article_pdr_xlsx/article_pdr_xlsx/objects/<model("article_pdr_xlsx.article_pdr_xlsx"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('article_pdr_xlsx.object', {
#             'object': obj
#         })