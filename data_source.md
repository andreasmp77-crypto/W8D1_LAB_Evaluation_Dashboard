# W8D1_LAB_Evaluation_Dashboard
- Week 8 / Day 1
- Student: Andreas Papachristophorou
- Course: AI Consulting & Integration 2026-07
- Date: 2026-08-25

# Data Source

This dashboard uses the Hotel Booking Demand dataset, containing 119,390 booking records from one city hotel and one resort hotel. The data covers bookings made between July 2015 and August 2017 and was obtained from the public TidyTuesday repository, based on the Hotel Booking Demand dataset published by Antonio, Almeida, and Nunes.

Source: https://github.com/rfordatascience/tidytuesday/tree/main/data/2020/2020-02-11  
Direct CSV: https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2020/2020-02-11/hotels.csv

The original dataset was inspected and cleaned using `hotel_data_clean_up.py`, producing `data/hotel_bookings_clean.csv` for Tableau. Cleaning converted `reservation_status_date` to a date, filled selected missing values, standardised “Undefined” categories as “Unknown,” created dashboard fields such as total guests and total nights, and removed records with zero guests or a negative ADR value; the original source file remains unchanged.