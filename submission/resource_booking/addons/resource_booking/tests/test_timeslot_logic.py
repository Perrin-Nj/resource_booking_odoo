from datetime import datetime, timedelta

from odoo.exceptions import ValidationError
from odoo.tests.common import TransactionCase


class TestTimeslotLogic(TransactionCase):

    def setUp(self):

        super(TestTimeslotLogic, self).setUp()
        # Get model classes from Odoo environment
        self.Timeslot = self.env['resource.booking.timeslot']
        self.ResourceType = self.env['resource.type']

        # Create test resource type that will be used in multiple tests
        self.resource = self.ResourceType.create({
            'name': 'Test Conference Room',
            'description': 'A test conference room',
        })

    def test_create_timeslot(self):
        start = datetime.now() + timedelta(days=1)
        end = start + timedelta(hours=1)

        timeslot = self.Timeslot.create({
            'resource_id': self.resource.id,
            'start_time': start,
            'end_time': end,
        })

        self.assertIsNotNone(timeslot.id)
        self.assertEqual(timeslot.start_time, start)
        self.assertEqual(timeslot.end_time, end)
        self.assertTrue(timeslot.is_available)

    def test_timeslot_overlap_detection(self):
        start1 = datetime.now() + timedelta(days=1)
        end1 = start1 + timedelta(hours=1)

        # Create first timeslot
        self.Timeslot.create({
            'resource_id': self.resource.id,
            'start_time': start1,
            'end_time': end1,
        })

        start2 = start1 + timedelta(minutes=30)
        end2 = start2 + timedelta(hours=1)

        with self.assertRaises(ValidationError):
            self.Timeslot.create({
                'resource_id': self.resource.id,
                'start_time': start2,
                'end_time': end2,
            })

    def test_timeslot_duration_calculation(self):
        start = datetime.now() + timedelta(days=1)
        end = start + timedelta(hours=2)

        timeslot = self.Timeslot.create({
            'resource_id': self.resource.id,
            'start_time': start,
            'end_time': end,
        })

        duration = (timeslot.end_time - timeslot.start_time).total_seconds() / 3600
        self.assertEqual(duration, 2.0)

    def test_timeslot_end_before_start_validation(self):
        start = datetime.now() + timedelta(days=1)
        end = start - timedelta(hours=1)

        with self.assertRaises(ValidationError):
            self.Timeslot.create({
                'resource_id': self.resource.id,
                'start_time': start,
                'end_time': end,
            })

    def test_timeslot_same_start_end_validation(self):
        start = datetime.now() + timedelta(days=1)

        with self.assertRaises(ValidationError):
            self.Timeslot.create({
                'resource_id': self.resource.id,
                'start_time': start,
                'end_time': start,
            })

    def test_non_overlapping_timeslots_allowed(self):
        start1 = datetime.now() + timedelta(days=1)
        end1 = start1 + timedelta(hours=1)

        # Create first timeslot
        slot1 = self.Timeslot.create({
            'resource_id': self.resource.id,
            'start_time': start1,
            'end_time': end1,
        })

        start2 = end1 + timedelta(minutes=15)
        end2 = start2 + timedelta(hours=1)

        slot2 = self.Timeslot.create({
            'resource_id': self.resource.id,
            'start_time': start2,
            'end_time': end2,
        })

        # Verify both were created successfully
        self.assertIsNotNone(slot1.id)
        self.assertIsNotNone(slot2.id)

    def test_timeslot_overlap_at_boundary(self):
        start1 = datetime.now() + timedelta(days=1)
        end1 = start1 + timedelta(hours=1)

        # Create first timeslot
        self.Timeslot.create({
            'resource_id': self.resource.id,
            'start_time': start1,
            'end_time': end1,
        })
        with self.assertRaises(ValidationError):
            self.Timeslot.create({
                'resource_id': self.resource.id,
                'start_time': end1,
                'end_time': end1 + timedelta(hours=1),
            })

    def test_timeslot_different_resources_no_overlap_check(self):
        resource2 = self.ResourceType.create({
            'name': 'Test Room 2',
            'description': 'Another test room',
        })

        start = datetime.now() + timedelta(days=1)
        end = start + timedelta(hours=1)

        slot1 = self.Timeslot.create({
            'resource_id': self.resource.id,
            'start_time': start,
            'end_time': end,
        })

        slot2 = self.Timeslot.create({
            'resource_id': resource2.id,
            'start_time': start,
            'end_time': end,
        })

        self.assertIsNotNone(slot1.id)
        self.assertIsNotNone(slot2.id)

    def test_timeslot_is_available_flag(self):
        start = datetime.now() + timedelta(days=1)
        end = start + timedelta(hours=1)

        timeslot = self.Timeslot.create({
            'resource_id': self.resource.id,
            'start_time': start,
            'end_time': end,
        })

        self.assertTrue(timeslot.is_available)

    def test_timeslot_requires_resource(self):
        start = datetime.now() + timedelta(days=1)
        end = start + timedelta(hours=1)

        with self.assertRaises(Exception):
            self.Timeslot.create({
                'start_time': start,
                'end_time': end,
            })

    def test_timeslot_requires_start_time(self):
        end = datetime.now() + timedelta(days=1, hours=1)

        with self.assertRaises(Exception):
            self.Timeslot.create({
                'resource_id': self.resource.id,
                'end_time': end,
            })

    def test_timeslot_requires_end_time(self):
        start = datetime.now() + timedelta(days=1)

        with self.assertRaises(Exception):
            self.Timeslot.create({
                'resource_id': self.resource.id,
                'start_time': start,
            })
