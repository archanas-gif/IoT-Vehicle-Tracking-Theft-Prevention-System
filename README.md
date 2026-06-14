# IoT Vehicle Tracking & Theft Prevention System

## Overview

This project is an IoT-based vehicle tracking and theft prevention system that monitors vehicle location using GPS data, detects geofence violations, and generates theft alerts. The system sends data to a ThingSpeak dashboard for real-time monitoring and stores location history in CSV and PDF reports.

## Features

* Real-time vehicle tracking
* GPS location simulation
* Geofence monitoring
* Theft detection alerts
* ThingSpeak cloud dashboard
* CSV data logging
* PDF report generation
* Data visualization charts

## Technologies Used

* Python
* ThingSpeak
* ESP32 (optional hardware implementation)
* GPS Module (NEO-6M)
* Pandas
* Matplotlib
* ReportLab

## Project Structure

* `python_simulation/` - Core modules
* `data/` - CSV logs
* `outputs/` - Reports and charts
* `images/` - Screenshots and diagrams

## How to Run

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Run the tracking system:

   ```bash
   python main.py
   ```

3. Generate reports:

   ```bash
   python generate_outputs.py
   ```

## Output

* Real-time location updates
* ThingSpeak dashboard graphs
* Vehicle logs in CSV format
* PDF tracking report
* Location and theft status charts

## Future Improvements

* Mobile application integration
* MQTT communication
* Remote engine lock/unlock
* SMS and email alerts
* AI-based theft prediction
