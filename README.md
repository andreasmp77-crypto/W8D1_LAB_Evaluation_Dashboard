# W8D1_LAB_Evaluation_Dashboard
- Week 8 / Day 1
- Student: Andreas Papachristophorou
- Course: AI Consulting & Integration 2026-07
- Date: 2026-08-25

# Hotel Booking Performance Dashboard

This project was created for the AI Consulting Bootcamp evaluation dashboard lab. It uses Tableau Public to present hotel booking performance data in a clear, stakeholder-friendly dashboard.

The dashboard explores Average Daily Rate (ADR) across booking records, hotel types, market segments, and guest countries. It includes an ADR distribution chart, hotel-type and market-segment comparisons, and a map showing average ADR by guest country.

## Tool Used

- Tableau Public

## Data Source

The project uses the public Hotel Booking Demand dataset from the TidyTuesday repository. The dataset contains hotel booking records from a city hotel and a resort hotel between July 2015 and August 2017.

See `data_source.md` for the source link and cleaning notes.

## Repository Structure

```text
W8D1_LAB_Evaluation_Dashboard/
│
├── .vscode/
│   └── VS Code workspace settings
│
├── data/
│   ├── hotels.csv
│   │   └── Original Hotel Booking Demand dataset
│   └── hotel_bookings_clean.csv
│       └── Cleaned dataset used in Tableau
│
├── screenshots/
│   └── Dashboard screenshots for submission
│
├── data_source.md
│   └── Data-source link, dataset description, and cleaning summary
│
├── hotel_data_clean_up.py
│   └── Python script used to inspect and clean the original dataset
│
└── evaluation_score_dashboard.twbx
    └── Packaged Tableau workbook containing the final dashboard
```

## Dashboard Contents

- Booking distribution by Average Daily Rate (ADR)
- Average ADR by hotel type
- Average ADR by booking market segment
- Average ADR by guest country map
- Interactive filters for exploring the data

## Notes

The cleaned dataset retains the original source file separately. Zero-ADR bookings were excluded from selected ADR comparison views to focus on positive-rate bookings.