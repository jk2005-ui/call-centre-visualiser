# Call Centre Visualiser — Python

**Language:** Python  
**Libraries:** Pygame, pytest

## Project Overview

A telecommunications simulation and visualization project that models customer accounts, phone lines, calling activity, billing, and different types of service contracts.

The application processes telecommunications event data and supports filtering and graphical visualization of call activity.

## Key Features

- **Customer and Phone Line Management:** Represents customers with multiple phone lines and associated call histories.
- **Contract-Based Billing:** Models month-to-month, term, and prepaid service contracts with different billing rules.
- **Call History Tracking:** Records incoming and outgoing calls and maintains customer activity histories.
- **Event Processing:** Processes chronological telecommunications events from structured JSON data.
- **Data Filtering:** Supports filtering call records by customer, call duration, and geographical location.
- **Geographical Visualization:** Uses Pygame to display call activity on a map.

## Technical Implementation

### Object-Oriented Design

The application separates responsibilities across several Python classes:

- `Customer` — Customer information and associated phone lines.
- `PhoneLine` — Individual phone line activity and billing.
- `Call` and `CallHistory` — Call records and communication history.
- `Bill` — Monthly billing information.
- `Contract` — Base class for telecommunications service contracts.
- `TermContract`, `MTMContract`, and `PrepaidContract` — Specialized billing models.
- `Filter` and its subclasses — Different strategies for filtering call records.

### Inheritance and Polymorphism

The project uses inheritance to represent different service contracts and filtering strategies.

Contract subclasses implement different billing behaviours while sharing a common interface, allowing the application to handle multiple contract types.

### Event Processing and Data Visualization

The application reads JSON event records, updates customer and phone line information, and provides a graphical interface for exploring call activity.

Filtering functionality allows users to examine subsets of call records based on selected criteria.

## Testing

The repository includes pytest tests covering customer creation, event processing, contract start dates, and filtering.

## Skills Demonstrated

- Object-oriented programming
- Inheritance and polymorphism
- Abstract interfaces and subclass specialization
- Event-driven data processing
- JSON data handling
- Data filtering and conditional logic
- Billing calculations and state management
- Automated testing with pytest
- Graphical data visualization using Pygame

## Repository Structure

The application is contained in the `a1-starter/` directory, with separate modules for customer management, contracts, billing, call records, filtering, and visualization.
