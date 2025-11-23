# Resource Booking Odoo Module

## Overview
The Resource Booking module for Odoo allows users to manage bookings for various resources. It provides a user-friendly interface for creating, viewing, and managing bookings, along with a REST API for integration with other systems.

## Features
- Create and manage bookings for different resource types.
- View available time slots for resources.
- Cancel bookings and view user-specific bookings.
- REST API endpoints for external access with JWT authentication.

## Installation
1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd resource_booking
   ```

2. **Set up the Docker environment**:
   Ensure you have Docker and Docker Compose installed. Run the following command to start the Odoo and PostgreSQL containers:
   ```
   docker-compose up -d
   ```

3. **Access Odoo**:
   Open your web browser and navigate to `http://localhost:8069`. Follow the setup instructions to create a new database.

4. **Install the module**:
   - Go to the Apps menu in Odoo.
   - Click on "Update Apps List".
   - Search for "Resource Booking" and install the module.

## Usage
- **Booking Management**: Navigate to the Resource Booking menu to create and manage bookings.
- **API Access**: Use the following endpoints for API operations:
  - **Get Available Slots**: `GET /api/booking/available_slots`
  - **Create Booking**: `POST /api/booking/create`
  - **Cancel Booking**: `POST /api/booking/cancel`
  - **List User Bookings**: `GET /api/booking/my_bookings`