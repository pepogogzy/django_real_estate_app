# Real Estate Management System

A Django web application for managing property information and agent profiles.

## Features

- Display a list of available properties with their details
- Add new properties with location, price, area, description and images
- Edit existing property information
- User authentication system with agent profiles
- Each agent can manage their own properties

## About

This project was developed as a laboratory exercise for the subject **Design of Human Computer Interaction** at FCSE(FINKI).

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run migrations:
   ```bash
   python manage.py migrate
   ```

3. Start the development server:
   ```bash
   python manage.py runserver
   ```

## Usage

- Visit the homepage to see all available properties
- Register an account and create an agent profile
- Add and edit your own properties
- Access the admin panel at `/admin/` for full management