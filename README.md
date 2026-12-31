# Hotel Bookings Dashboard

## Install
    python -m pip install -r requirements.txt

## Run
    python -m streamlit run app.py

## Dataset
Hotel Booking Demand, file `data/hotel_bookings.csv`
- Link: https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- Original authors: Nuno Antonio, Ana de Almeida, Luis Nunes (Data in Brief, 2019)
- License: CC BY 4.0

## Cleaning
- Removed exact duplicate rows (assumption: no booking ID, so identical rows are treated as repeats)
- Filled missing values, removed zero-guest rows and prices below 0 or above 1000
- Built `arrival_date` from the year, month and day columns

## Main insights
(Write 4 to 5 insights in your own words after exploring the dashboard.)
