

{
    'name': 'Event management system',
    'version': '19.0.1.0',
    'sequence': 1,
    'category': 'Generic Modules/Sales',
    'description':
        """
        This Module add below functionality into odoo

        - event\n

    """,
    'summary': 'Event',
    'author': 'DevIntelle Consulting Service Pvt.Ltd',
    'website': 'http://www.devintellecs.com',
    'depends': ['base'],
    'data': [
      'security/ir.model.access.csv',
      'data/sequence.xml',
      'view/main_menu_view.xml',
      'view/types.xml',
      
      'view/registration.xml',
      'view/organizer.xml',
      'view/inherit_customer.xml',
     
     
      
     
    ],
    'test': [],
    'css': [],
    'qweb': [],
    'js': [],
    'images': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}

# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
