{    'name': 'block sale order confirmation',
    'version': '1.0',
    'summary': 'block sale order confirmation',
    'category': 'Real Estate',
    'depends': ['base','contacts','account','sale'],
    'data': [
        'security/ir.model.access.csv',
        'views/res_partner_view.xml',
    ],
    'installable': True,
    'application': True,
}