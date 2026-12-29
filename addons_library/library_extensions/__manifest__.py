{
    'name': 'Library Extensions',
    'version': '17.0.1.0',
    'category': 'Extra Tools',
    'summary': 'Extensions for Library Management',

    'depends': [
        'library',
    ],

    'data': [
        'security/ir.model.access.csv',
        'views/book_category_views.xml',
        'views/book_views.xml',
    ],

    'installable': True,
    'application': False,
}
