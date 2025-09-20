# Referral Program Fraud Detection System

## Overview
This project implements a data engineering pipeline to detect fraud in a referral program. It processes multiple datasets, applies data cleaning and transformation, and implements business logic checks to identify valid and invalid referral rewards.

## Features
- Load and profile multiple CSV datasets.
- Clean and process data (handle missing values, correct data types, format strings).
- Convert timestamps to local time.
- Join related tables and derive new columns.
- Implement fraud detection logic with business rules.
- Output a final report as a CSV file.

## Requirements
- Python 3.9+
- Docker

## Setup Instructions

### Local Setup
1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```bash
   cd take-home-test_DE_intern
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the pipeline:
   ```bash
   python pipeline.py
   ```

### Docker Setup
1. Build the Docker image:
   ```bash
   docker build -t referral-fraud-detection .
   ```
2. Run the Docker container:
   ```bash
   docker run --rm -v $(pwd):/app referral-fraud-detection
   ```
   The final report will be saved in the project directory as `final_report.csv`.

## Fraud Detection Logic
The fraud detection logic validates referral rewards based on the following rules:
- **Valid Conditions:**
  - Reward > 0
  - Status is "Berhasil"
  - Transaction exists and is PAID
  - Referral type is NEW
  - Transaction occurs after the referral
  - Referrer is active and not deleted
  - Reward is granted in the same month as the transaction
- **Invalid Conditions:**
  - Reward > 0 but incorrect status
  - Missing transaction or reward value
  - Transaction occurs before the referral

## Deliverables
- `pipeline.py`: Python script for the data pipeline.
- `Dockerfile`: Docker configuration.
- `requirements.txt`: Python dependencies.
- `final_report.csv`: Final output report.
- Data dictionary: Explanation of columns in the output report.

## Author
Springer Capital Details
