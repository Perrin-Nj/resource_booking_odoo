from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Timeslot(models.Model):
    _name = 'resource.booking.timeslot'
    _description = 'Timeslot for Resource Booking'

    start_time = fields.Datetime(
        string='Start Time',
        required=True,
        help='The start date and time of the available timeslot'
    )
    end_time = fields.Datetime(
        string='End Time',
        required=True,
        help='The end date and time of the available timeslot'
    )
    resource_id = fields.Many2one(
        'resource.type',
        string='Resource',
        required=True,
        help='The associated resource types'
    )
    is_available = fields.Boolean(
        string='Is Available',
        default=True,
        help='Indicates whether this timeslot is still available for booking'
    )

    @api.constrains('start_time', 'end_time')
    def _check_timeslot_validity(self):
        for record in self:
            if record.start_time >= record.end_time:
                raise ValidationError("End time must be after start time")

    @api.constrains('start_time', 'end_time', 'resource_id')
    def _check_overlap(self):
        for record in self:
            overlapping = self.search([
                ('id', '!=', record.id),
                ('resource_id', '=', record.resource_id.id),
                ('start_time', '<', record.end_time),
                ('end_time', '>', record.start_time),
            ])
            if overlapping:
                raise ValidationError("Timeslot overlaps with existing booking"
                                      )
