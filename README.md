# IPL Cricket Analytics Dashboard

A professional data visualization dashboard for the Indian Premier League (IPL) cricket tournament. Built with Python, Streamlit, and Plotly.

![IPL Logo](images/team/IPL.png)

## Overview

This interactive dashboard provides comprehensive analytics for IPL matches from 2008-2020, including team performance, player statistics, match details, and venue analysis.

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3.8+ | Core programming language |
| Streamlit | Web application framework |
| Plotly | Interactive visualizations |
| Pandas | Data manipulation and analysis |
| HTML/CSS | Custom styling and layout |

## Project Structure

```
Ipl_dashboard/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
├── data/                     # Data files
│   ├── matches.csv          # IPL match data (2008-2020)
│   └── deliveries.csv       # Ball-by-ball delivery data
├── images/                   # Image assets
│   ├── team/                # Team logos
│   │   ├── IPL.png         # IPL official logo
│   │   ├── CSK.png         # Chennai Super Kings
│   │   ├── MI.png          # Mumbai Indians
│   │   ├── RCB.png         # Royal Challengers Bangalore
│   │   ├── KRR.png         # Kolkata Knight Riders
│   │   ├── SH.png          # Sunrisers Hyderabad
│   │   ├── RR.png          # Rajasthan Royals
│   │   ├── PK.png          # Punjab Kings
│   │   ├── DC.jpg          # Delhi Capitals
│   │   ├── GT.png          # Gujarat Titans
│   │   └── LS.png          # Lucknow Super Giants
│   └── players/             # Player profile images
└── screenshots_dashboard/   # Dashboard screenshots
    ├── home.png            # Overview tab screenshot
    ├── team.png            # Team insights screenshot
    └── match.png           # Match center screenshot
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. Clone or download this repository:
```bash
cd c:\Ipl_dashboard
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:
- Windows:
```bash
venv\Scripts\activate
```
- Mac/Linux:
```bash
source venv/bin/activate
```

4. Install required dependencies:
```bash
pip install -r requirements.txt
```

Required packages will be installed:
- streamlit==1.28.0
- pandas==2.0.3
- numpy==1.24.3
- plotly==5.15.0
- matplotlib==3.7.2
- seaborn==0.12.2

## Running the Application

1. Navigate to the project directory:
```bash
cd c:\Ipl_dashboard
```

2. Run the Streamlit application:
```bash
python -m streamlit run app.py
```

3. The dashboard will open automatically in your browser at:
```
http://localhost:8501
```

## Features

### 1. Overview Dashboard
- Total matches played statistics
- Team and venue counts
- Toss impact analysis
- Top MVP player tracking
- Championship wins by team
- Season-wise match distribution
- Top venues by matches played

### 2. Team Insights
- Team selection dropdown
- Team logo display
- Win/loss statistics with percentage
- Win rate donut chart
- Toss decision impact analysis

### 3. Player Performance Analytics
- **Batting Statistics:**
  - Top run scorers
  - Strike rate analysis
  - Player profile cards with images
  
- **Bowling Statistics:**
  - Top wicket takers
  - Economy rate analysis
  - Bowler performance matrix

### 4. Match Center
- Match filtering by team
- Date-wise match selection
- Team logos display
- Match result details
- Date, venue, toss, and MVP information

## Data Source

The dashboard uses the [IPL Complete Dataset (2008-2020) from Kaggle](https://www.kaggle.com/patrickb1912/ipl-complete-dataset-20082020):
- **matches.csv**: Contains match-level data (756 matches)
- **deliveries.csv**: Contains ball-by-ball delivery data

## Screenshots

### Overview Dashboard
![Home Dashboard](screenshots_dashboard/home.png)

### Team Insights
![Team Analysis](screenshots_dashboard/team.png)

### Match Center
![Match Details](screenshots_dashboard/match.png)

## Customization

### Adding Team Logos
Place team logo images in `images/team/` directory with the following naming convention:
- CSK.png - Chennai Super Kings
- MI.png - Mumbai Indians
- RCB.png - Royal Challengers Bangalore
- etc.

### Adding Player Images
Place player profile images in `images/players/` directory with naming format:
- `FirstName_LastName.jpg`
- Example: `Virat_Kohli.jpg`, `Rohit_Sharma.jpg`

## Troubleshooting

### Common Issues

1. **Module not found error:**
   - Ensure all requirements are installed: `pip install -r requirements.txt`

2. **Port already in use:**
   - Change the port: `streamlit run app.py --server.port 8502`

3. **Images not loading:**
   - Verify image files exist in the correct directories
   - Check file naming matches the mapping in `app.py`

4. **Data not loading:**
   - Ensure `matches.csv` and `deliveries.csv` exist in the `data/` folder

## Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge

## License

This project is for educational purposes. IPL data sourced from Kaggle.

## Author

Built with Streamlit and Plotly for IPL cricket data analysis.

---

For issues or improvements, please refer to the project documentation or create a ticket.
