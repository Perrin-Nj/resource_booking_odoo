# Resource Booking Odoo Module By Nj

## Overview
The Resource Booking module for Odoo allows users to manage bookings for various resources. It provides a user-friendly interface for creating, viewing, and managing bookings, along with a REST API for integration with other systems.

## Features
- Create and manage bookings for different resource types.
- View available time slots for resources.
- Cancel bookings with reasons.
- List all bookings made by a user.
- REST API endpoints for external access.

## Installation
1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd resource_booking
   ```

2. **Set Up Docker**
   Ensure you have Docker and Docker Compose installed. Run the following command to start the Odoo and PostgreSQL containers:
   ```bash
   docker-compose up -d
   ```

3. **Access Odoo**
   Open your web browser and navigate to `http://localhost:8069`. Follow the setup instructions to create a new database.

4. **Install the Module**
   - Go to the Apps menu in Odoo.
   - Click on "Update Apps List".
   - Search for "Resource Booking" and install the module.

## Usage
- **Creating a Booking**: Navigate to the bookings section and fill in the required details to create a new booking.
- **Viewing Available Slots**: Use the available slots API endpoint to check for free time slots for a specific resource.
- **Canceling a Booking**: Select a booking and choose the option to cancel it, providing a reason if necessary.
- **Listing User Bookings**: Access your bookings through the user bookings API endpoint.

## API Endpoints
- **Get Available Slots**: `GET /api/booking/available_slots`
- **Create Booking**: `POST /api/booking/create`
- **Cancel Booking**: `POST /api/booking/cancel`
- **List User Bookings**: `GET /api/booking/my_bookings`

## Testing
To run the unit tests and check code coverage, use the following command:
```bash
pytest --cov=addons/resource_booking/tests
```

## Documentation
For detailed deployment and testing instructions, refer to the following files:
- [DEPLOYMENT.md](docs/DEPLOYMENT.md)
- [TESTING.md](docs/TESTING.md)

## License
This module is licensed under the MIT License. See the LICENSE file for more details.