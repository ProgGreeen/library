# -*- coding: utf-8 -*-

from odoo import models, fields, api


class LibraryBookCategory(models.Model):

    ######################
    # Private attributes #
    ######################
    _name = 'library.book.category'
    _description = 'Book Category'

    ###################
    # Default methods #
    ###################
    name = fields.Char(
        string='Category Name',
        required=True
    )

    ######################
    # Fields declaration #
    ######################

    ##############################
    # Compute and search methods #
    ##############################

    ############################
    # Constrains and onchanges #
    ############################
    _sql_constraints = [
        (
            'unique_category_name',
            'UNIQUE(name)',
            'Category name must be unique!'
        ),
    ]

    #########################
    # CRUD method overrides #
    #########################

    ##################
    # Action methods #
    ##################

    ####################
    # Business methods #
    ####################
