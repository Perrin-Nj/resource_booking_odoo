from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Booking(models.Model):
    _name = 'resource.booking'
    _description = 'Resource Booking'

    name = fields.Char(
        string='Booking Reference',
        readonly=True,
        copy=False,
        help='Auto-generated unique booking reference (exple., BOOK-00001)'
    )
    user_id = fields.Many2one(
        'res.users',
        string='User',
        required=True,
        help='The user who is making the booking'
    )
    resource_id = fields.Many2one(
        'resource.type',
        string='Resource',
        required=True,
        help='The resource being booked (e.g., Conference Room)'
    )
    timeslot_id = fields.Many2one(
        'resource.booking.timeslot',
        string='Timeslot',
        required=True,
        help='The specific timeslot for which the resource is being booked'
    )
    status = fields.Selection(
        [
            ('pending', 'Pending'),
            ('confirmed', 'Confirmed'),
            ('cancelled', 'Cancelled')
        ],
        string='Status',
        default='pending',
        help="""The current status of the booking.
          Pending=awaiting confirmation,
            Confirmed=approved, Cancelled=not valid"""
    )
    cancellation_reason = fields.Text(
        string='Cancellation Reason',
        help='The reason provided by the user'
        ' for cancelling the booking (optional)'
    )
    booking_date = fields.Datetime(
        string='Booking Date',
        default=fields.Datetime.now,
        readonly=True,
        help='The timestamp when the booking '
        'was created (auto-set on creation)'
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if 'name' not in vals or not vals['name']:
                vals['name'] = self.env['ir.sequence'].next_by_code('resource.booking') or 'BOOK-00000'
        return super(Booking, self).create(vals_list)

    @api.constrains('timeslot_id', 'status')
    def _check_timeslot_availability(self):
        for record in self:
            if record.status != 'cancelled':
                existing = self.search([
                    ('id', '!=', record.id),
                    ('timeslot_id', '=', record.timeslot_id.id),
                    ('status', '!=', 'cancelled'),
                ])
                if existing:
                    raise ValidationError("This timeslot is already booked")

    def cancel_booking(self, reason=''):
        for record in self:
            if record.status == 'cancelled':
                raise ValidationError("Booking is already cancelled")
            record.status = 'cancelled'
            record.cancellation_reason = reason

    def confirm_booking(self):
        for record in self:
            if record.status == 'cancelled':
                raise ValidationError("Cannot confirm a cancelled booking")
            record.status = 'confirmed'
