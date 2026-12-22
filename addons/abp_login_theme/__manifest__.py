{
    'name': 'Able Pack Login Theme',
    'category': 'Hidden',
    'sequence': 24,
    'summary': 'Branded two-panel login page',
    'author': 'Victor Imannuel (Child of God)',
    'version': '17.0.1.0.0',
    'description': """
Replaces the default login layout with a two-panel page: Able Pack brand panel on the
left, the standard Odoo login form on the right. Colors come from the company settings
fallbacks below. No models, no data changes: uninstalling the module restores the default page.
    """,
    'depends': [
        'web',
        'website',
        'auth_signup',
    ],
    'data': [
        'views/login_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'abp_login_theme/static/src/css/login.css',
            'abp_login_theme/static/src/js/login.js',
        ],
    },
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
}
