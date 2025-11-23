from odoo import fields, models


class ResourceType(models.Model):
    _name = 'resource.type'
    _description = 'Resource Type'

    name = fields.Char(
        string='Name',
        required=True,
        help='The name of the resource type'
    )
    description = fields.Text(
        string='Description',
        help='A detailed description of the resource type and its features'
    )
