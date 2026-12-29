from odoo import models, fields


class LibraryBook(models.Model):
    _inherit = 'library.book'

    # Author of the book
    author_id = fields.Many2one(
        'res.partner',
        string='Author',
        required=True
    )

    # Categories assigned to the book
    category_id = fields.Many2many(
        'library.book.category',
        string='Categories'
    )
