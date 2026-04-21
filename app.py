import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
import base64

def get_image_base64(image_path):
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    return None

def get_team_logo(team_name):
    team_mapping = {
        'Chennai Super Kings': 'CSK.png',
        'Mumbai Indians': 'MI.png',
        'Royal Challengers Bangalore': 'RCB.png',
        'Kolkata Knight Riders': 'KRR.png',
        'Sunrisers Hyderabad': 'SH.png',
        'Rajasthan Royals': 'RR.png',
        'Kings XI Punjab': 'PK.png',
        'Punjab Kings': 'PK.png',
        'Delhi Daredevils': 'DC.jpg',
        'Delhi Capitals': 'DC.jpg',
        'Gujarat Titans': 'GT.png',
        'Lucknow Super Giants': 'LS.png',
        'Rising Pune Supergiants': None,
        'Gujarat Lions': None,
        'Deccan Chargers': None,
        'Kochi Tuskers Kerala': None,
        'Pune Warriors': None
    }
    logo_file = team_mapping.get(team_name)
    if logo_file:
        logo_path = os.path.join("images", "team", logo_file)
        return logo_path if os.path.exists(logo_path) else None
    return None

def get_player_image(player_name):
    clean_name = player_name.replace(' ', '_')
    for ext in ['.jpg', '.png', '.jpeg']:
        img_path = os.path.join("images", "players", f"{clean_name}{ext}")
        if os.path.exists(img_path):
            return img_path
    return None

def get_ipl_logo():
    ipl_path = os.path.join("images", "team", "IPL.png")
    return ipl_path if os.path.exists(ipl_path) else None

st.set_page_config(
    page_title="IPL Analytics | Indian Premier League",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Roboto+Condensed:wght@400;700&family=Open+Sans:wght@400;600&display=swap');
    
    * {
        font-family: 'Open Sans', sans-serif;
    }
    
    .main {
        background: #f5f5f0;
        background-image: linear-gradient(180deg, #f5f5f0 0%, #e8e8e0 100%);
    }
    
    /* Header - Cricket Scoreboard Style */
    .main-header {
        font-family: 'Roboto Condensed', sans-serif;
        font-size: 2.8rem;
        font-weight: 700;
        color: #1a472a;
        text-align: center;
        margin-bottom: 0.3rem;
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    .sub-header {
        font-size: 1rem;
        color: #5a7d5a;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: 600;
    }

    .stat-card {
        background: #ffffff;
        border: 3px solid #1a472a;
        border-radius: 4px;
        padding: 1.5rem;
        box-shadow: 4px 4px 0px #c4a35a;
        text-align: center;
    }
    
    .stat-value {
        font-family: 'Roboto Condensed', sans-serif;
        font-size: 2.8rem;
        font-weight: 700;
        color: #1a472a;
        line-height: 1;
    }
    
    .stat-label {
        font-size: 0.75rem;
        color: #666;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-top: 0.5rem;
        font-weight: 600;
    }
    
    /* Team Cards */
    .team-card {
        background: #fff;
        border: 2px solid #ddd;
        border-radius: 8px;
        padding: 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    /* Section Headers */
    h1, h2, h3, h4 {
        font-family: 'Roboto Condensed', sans-serif !important;
        color: #1a472a !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Tabs - Ground Pass Style */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background-color: #1a472a;
        padding: 8px;
        border-radius: 8px 8px 0 0;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #2d5a3d;
        color: #c4a35a;
        border-radius: 4px;
        padding: 12px 24px;
        font-family: 'Roboto Condensed', sans-serif;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        border: none;
    }
    
    .stTabs [aria-selected="true"] {
        background: #c4a35a !important;
        color: #1a472a !important;
    }
    
    /* Sidebar - Pavilion Style */
    div[data-testid="stSidebar"] {
        background: #1a472a;
        border-right: 4px solid #c4a35a;
    }
    
    .sidebar-title {
        font-family: 'Roboto Condensed', sans-serif;
        color: #c4a35a;
        font-size: 1.4rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 1rem;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    /* Form Labels */
    .stSelectbox label, .stMultiselect label, .stSlider label {
        color: #c4a35a !important;
        font-family: 'Roboto Condensed', sans-serif !important;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-size: 0.85rem !important;
    }
    
    /* Player Profile Card */
    .player-card {
        background: #fff;
        border: 2px solid #1a472a;
        border-radius: 12px;
        padding: 1rem;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    .player-avatar {
        width: 80px;
        height: 80px;
        background: linear-gradient(135deg, #1a472a 0%, #2d5a3d 100%);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #c4a35a;
        font-family: 'Roboto Condensed', sans-serif;
        font-size: 2rem;
        font-weight: 700;
        margin: 0 auto;
        border: 4px solid #c4a35a;
    }
    
    /* Cricket Pitch Divider */
    .pitch-divider {
        height: 6px;
        background: linear-gradient(90deg, #8b4513 0%, #d2691e 50%, #8b4513 100%);
        margin: 1.5rem 0;
        border-radius: 3px;
    }
    
    /* Trophy/Gold Accent */
    .gold-accent {
        color: #c4a35a;
    }
    
    /* Metrics in rows */
    .metric-box {
        background: #fff;
        border-left: 5px solid #1a472a;
        padding: 1rem;
        margin: 0.5rem 0;
    }
    
    .metric-title {
        font-family: 'Roboto Condensed', sans-serif;
        font-size: 0.8rem;
        color: #666;
        text-transform: uppercase;
    }
    
    .metric-number {
        font-family: 'Roboto Condensed', sans-serif;
        font-size: 1.8rem;
        color: #1a472a;
        font-weight: 700;
    }
</style>
""", unsafe_allow_html=True)

TEAM_COLORS = {
    'Chennai Super Kings': '#FFFF00',
    'Mumbai Indians': '#004BA0',
    'Royal Challengers Bangalore': '#EC1C24',
    'Kolkata Knight Riders': '#3A225D',
    'Sunrisers Hyderabad': '#FF822A',
    'Rajasthan Royals': '#254AA5',
    'Kings XI Punjab': '#ED1B24',
    'Punjab Kings': '#ED1B24',
    'Delhi Daredevils': '#00008B',
    'Delhi Capitals': '#00008B',
    'Gujarat Titans': '#1B2133',
    'Lucknow Super Giants': '#FF4500',
    'Rising Pune Supergiants': '#D11D9E',
    'Gujarat Lions': '#F1635F',
    'Deccan Chargers': '#8B0000',
    'Kochi Tuskers Kerala': '#E9408D',
    'Pune Warriors': '#2F4F4F'
}

@st.cache_data
def load_data():
    matches_path = os.path.join("data", "matches.csv")
    deliveries_path = os.path.join("data", "deliveries.csv")
    
    if os.path.exists(matches_path):
        matches = pd.read_csv(matches_path)
        matches['date'] = pd.to_datetime(matches['date'])
        matches['season'] = matches['season'].astype(str)
    else:
        matches = pd.DataFrame()
    
    if os.path.exists(deliveries_path):
        deliveries = pd.read_csv(deliveries_path)
    else:
        deliveries = pd.DataFrame()
    
    return matches, deliveries

matches_df, deliveries_df = load_data()

ipl_logo_path = get_ipl_logo()
if ipl_logo_path:
    ipl_b64 = get_image_base64(ipl_logo_path)
    st.markdown(f"""
        <div style="text-align: center; margin-bottom: 10px;">
            <img src="data:image/png;base64,{ipl_b64}" style="height: 80px; width: auto;">
        </div>
    """, unsafe_allow_html=True)

st.markdown('<p class="main-header">IPL Cricket Analytics Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Indian Premier League | 2008-2020 Season Analysis</p>', unsafe_allow_html=True)

st.sidebar.markdown('<p class="sidebar-title">Dashboard Controls</p>', unsafe_allow_html=True)

if 'season' in matches_df.columns:
    seasons = sorted(matches_df['season'].unique(), reverse=True)
    selected_season = st.sidebar.selectbox("Select Season", ["All"] + list(seasons))
else:
    selected_season = "All"

if selected_season != "All":
    filtered_matches = matches_df[matches_df['season'] == selected_season]
else:
    filtered_matches = matches_df

tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Team Insights", "Player Stats", "Match Center"])

with tab1:
    if len(filtered_matches) > 0:
        total_matches = len(filtered_matches)
        total_teams = len(set(filtered_matches['team1'].unique()) | set(filtered_matches['team2'].unique()))
        total_venues = filtered_matches['city'].nunique() if 'city' in filtered_matches.columns else 0
        seasons_count = filtered_matches['season'].nunique() if 'season' in filtered_matches.columns else 0
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.markdown(f"""
                <div class="stat-card">
                    <div class="stat-value">{total_matches:,}</div>
                    <div class="stat-label">Total Matches</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
                <div class="stat-card">
                    <div class="stat-value">{total_teams}</div>
                    <div class="stat-label">Teams</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
                <div class="stat-card">
                    <div class="stat-value">{total_venues}</div>
                    <div class="stat-label">Venues</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col4:
            toss_bat_wins = len(filtered_matches[(filtered_matches['toss_decision'] == 'bat') & 
                                                  (filtered_matches['toss_winner'] == filtered_matches['winner'])])
            toss_field_wins = len(filtered_matches[(filtered_matches['toss_decision'] == 'field') & 
                                                     (filtered_matches['toss_winner'] == filtered_matches['winner'])])
            st.markdown(f"""
                <div class="stat-card">
                    <div class="stat-value">{toss_bat_wins + toss_field_wins}</div>
                    <div class="stat-label">Toss Wins → Match Wins</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col5:
            if 'player_of_match' in filtered_matches.columns:
                pom_counts = filtered_matches['player_of_match'].value_counts().head(1)
                top_player = pom_counts.index[0] if len(pom_counts) > 0 else "N/A"
                top_count = pom_counts.iloc[0] if len(pom_counts) > 0 else 0
            else:
                top_player = "N/A"
                top_count = 0
            st.markdown(f"""
                <div class="stat-card">
                    <div class="stat-value" style="font-size: 1.2rem;">{top_player[:12]}</div>
                    <div class="stat-label">Top MVP ({top_count})</div>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col_left, col_right = st.columns(2)
        
        with col_left:
            st.markdown("### Championship Wins by Team")
            
            if 'winner' in filtered_matches.columns:
                if selected_season == "All":
                    final_matches = filtered_matches.groupby('season').tail(1)
                    champ_counts = final_matches['winner'].value_counts().reset_index()
                else:
                    champ_counts = filtered_matches['winner'].value_counts().reset_index()
                
                champ_counts.columns = ['Team', 'Wins']
                
                colors = [TEAM_COLORS.get(team, '#888888') for team in champ_counts['Team']]
                
                fig = px.bar(
                    champ_counts.head(10),
                    x='Wins',
                    y='Team',
                    orientation='h',
                    color='Team',
                    color_discrete_sequence=colors,
                    text='Wins',
                    height=400
                )
                fig.update_layout(
                    plot_bgcolor='#f5f5f0',
                    paper_bgcolor='#f5f5f0',
                    font=dict(color='#1a472a', family='Roboto Condensed'),
                    xaxis=dict(gridcolor='#d0d0c8', title_font=dict(size=14)),
                    yaxis=dict(gridcolor='#d0d0c8'),
                    xaxis_title="Championships",
                    yaxis_title="",
                    showlegend=False,
                    margin=dict(l=150, r=20, t=30, b=20)
                )
                st.plotly_chart(fig, use_container_width=True)
        
        with col_right:
            st.markdown("### Matches Played Per Season")
            
            if 'season' in matches_df.columns:
                season_matches = matches_df.groupby('season').size().reset_index(name='Matches')
                season_matches['season'] = season_matches['season'].astype(str)
                
                fig = px.area(
                    season_matches,
                    x='season',
                    y='Matches',
                    color_discrete_sequence=['#1a472a'],
                    height=400
                )
                fig.update_traces(fillcolor='rgba(26,71,42,0.3)', line=dict(color='#1a472a', width=3))
                fig.update_layout(
                    plot_bgcolor='#f5f5f0',
                    paper_bgcolor='#f5f5f0',
                    font=dict(color='#1a472a', family='Roboto Condensed'),
                    xaxis=dict(gridcolor='#d0d0c8', title_font=dict(size=14)),
                    yaxis=dict(gridcolor='#d0d0c8'),
                    xaxis_title="Season",
                    yaxis_title="Matches",
                    margin=dict(l=50, r=20, t=30, b=50)
                )
                st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("### Top Venues by Matches")
        
        if 'city' in filtered_matches.columns:
            venue_stats = filtered_matches['city'].value_counts().head(10).reset_index()
            venue_stats.columns = ['City', 'Matches']
            
            fig = px.bar(
                venue_stats,
                x='City',
                y='Matches',
                color='Matches',
                color_continuous_scale='Greens',
                text='Matches',
                height=350
            )
            fig.update_layout(
                plot_bgcolor='#f5f5f0',
                paper_bgcolor='#f5f5f0',
                font=dict(color='#1a472a', family='Roboto Condensed'),
                xaxis=dict(gridcolor='#d0d0c8', title_font=dict(size=12)),
                yaxis=dict(gridcolor='#d0d0c8'),
                xaxis_title="",
                yaxis_title="Number of Matches",
                coloraxis_showscale=False,
                margin=dict(l=50, r=20, t=30, b=50)
            )
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No data available for the selected season.")

with tab2:
    st.markdown("### Team Performance Deep Dive")
    
    if len(filtered_matches) > 0:
        all_teams = sorted(list(set(filtered_matches['team1'].unique()) | set(filtered_matches['team2'].unique())))
        
        col_team1, col_team2 = st.columns([1, 3])
        
        with col_team1:
            selected_team = st.selectbox("Select Team", all_teams)
        
        if selected_team:
            team_logo_path = get_team_logo(selected_team)
            if team_logo_path:
                logo_b64 = get_image_base64(team_logo_path)
                st.markdown(f"""
                    <div style="text-align: center; margin-bottom: 20px;">
                        <img src="data:image/png;base64,{logo_b64}" style="height: 100px; width: auto;">
                        <h2 style="font-family: 'Roboto Condensed'; color: #1a472a; margin-top: 10px;">{selected_team}</h2>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"<h2 style='text-align: center; color: #1a472a;'>{selected_team}</h2>", unsafe_allow_html=True)
            
            team_data = filtered_matches[
                (filtered_matches['team1'] == selected_team) | 
                (filtered_matches['team2'] == selected_team)
            ].copy()
            
            team_wins = len(team_data[team_data['winner'] == selected_team])
            team_losses = len(team_data) - team_wins
            win_rate = (team_wins / len(team_data) * 100) if len(team_data) > 0 else 0
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"""
                    <div class="stat-card">
                        <div class="stat-value">{len(team_data)}</div>
                        <div class="stat-label">Total Matches</div>
                    </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                    <div class="stat-card" style="border-color: #2d5a3d;">
                        <div class="stat-value" style="color: #2d5a3d;">{team_wins}</div>
                        <div class="stat-label">Wins</div>
                    </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                    <div class="stat-card" style="border-color: #8b4513;">
                        <div class="stat-value" style="color: #8b4513;">{team_losses}</div>
                        <div class="stat-label">Losses</div>
                    </div>
                """, unsafe_allow_html=True)
            
            with col4:
                st.markdown(f"""
                    <div class="stat-card" style="border-color: #c4a35a;">
                        <div class="stat-value" style="color: #c4a35a;">{win_rate:.1f}%</div>
                        <div class="stat-label">Win Rate</div>
                    </div>
                """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            col_chart1, col_chart2 = st.columns(2)
            
            with col_chart1:
                st.markdown("#### Win/Loss Distribution")
                
                fig = go.Figure(data=[go.Pie(
                    labels=['Wins', 'Losses'],
                    values=[team_wins, team_losses],
                    hole=.6,
                    marker_colors=['#2d5a3d', '#8b4513'],
                    textinfo='percent',
                    textfont=dict(size=16, color='#1a472a')
                )])
                fig.update_layout(
                    showlegend=True,
                    legend=dict(orientation="h", yanchor="bottom", y=-0.1, xanchor="center", x=0.5, 
                              font=dict(color='#1a472a', family='Roboto Condensed', size=12)),
                    plot_bgcolor='#f5f5f0',
                    paper_bgcolor='#f5f5f0',
                    font=dict(color='#1a472a', family='Roboto Condensed'),
                    height=350,
                    margin=dict(l=20, r=20, t=30, b=20),
                    annotations=[dict(text=f'{win_rate:.0f}%', x=0.5, y=0.5, font_size=28, showarrow=False, 
                                     font_color='#1a472a', font_family='Roboto Condensed')]
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col_chart2:
                st.markdown("#### Toss Decision Impact")
                
                if 'toss_winner' in team_data.columns and 'toss_decision' in team_data.columns:
                    team_toss = team_data[team_data['toss_winner'] == selected_team]
                    
                    if len(team_toss) > 0:
                        toss_bat = len(team_toss[team_toss['toss_decision'] == 'bat'])
                        toss_field = len(team_toss[team_toss['toss_decision'] == 'field'])
                        
                        toss_data = pd.DataFrame({
                            'Decision': ['Bat First', 'Field First'],
                            'Count': [toss_bat, toss_field]
                        })
                        
                        fig = px.bar(
                            toss_data,
                            x='Decision',
                            y='Count',
                            color='Decision',
                            color_discrete_sequence=['#c4a35a', '#1a472a'],
                            text='Count',
                            height=350
                        )
                        fig.update_layout(
                            plot_bgcolor='#f5f5f0',
                            paper_bgcolor='#f5f5f0',
                            font=dict(color='#1a472a', family='Roboto Condensed'),
                            showlegend=False,
                            xaxis=dict(gridcolor='#d0d0c8'),
                            yaxis=dict(gridcolor='#d0d0c8'),
                            xaxis_title="",
                            yaxis_title="Times Chosen",
                            margin=dict(l=50, r=20, t=30, b=20)
                        )
                        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No team data available.")

with tab3:
    st.markdown("### Player Performance Analytics")

    if len(deliveries_df) > 0:
        st.success("Full ball-by-ball data loaded (2008-2020)")

        tab_bat, tab_bowl = st.tabs(["Batting", "Bowling"])
        
        with tab_bat:
            if 'batsman' in deliveries_df.columns and 'batsman_runs' in deliveries_df.columns:
                batting_stats = deliveries_df.groupby('batsman').agg({
                    'batsman_runs': 'sum',
                    'ball': 'count',
                    'match_id': 'nunique'
                }).reset_index()
                batting_stats.columns = ['Player', 'Runs', 'Balls', 'Matches']
                batting_stats['Strike Rate'] = (batting_stats['Runs'] / batting_stats['Balls'] * 100).round(2)
                batting_stats['Average'] = batting_stats['Runs'] / batting_stats['Matches']
                batting_stats = batting_stats[batting_stats['Balls'] >= 100]
                batting_stats = batting_stats.sort_values('Runs', ascending=False).head(15)
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("#### Top Run Scorers")
                    
                    fig = px.bar(
                        batting_stats.head(10),
                        x='Player',
                        y='Runs',
                        color='Strike Rate',
                        color_continuous_scale='Greens',
                        text='Runs',
                        height=400
                    )
                    fig.update_layout(
                        plot_bgcolor='#f5f5f0',
                        paper_bgcolor='#f5f5f0',
                        font=dict(color='#1a472a', family='Roboto Condensed'),
                        xaxis=dict(gridcolor='#d0d0c8', tickangle=45),
                        yaxis=dict(gridcolor='#d0d0c8'),
                        xaxis_title="",
                        yaxis_title="Total Runs",
                        margin=dict(l=50, r=20, t=30, b=100)
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    st.markdown("#### Strike Rate vs Runs")
                    
                    fig = px.scatter(
                        batting_stats,
                        x='Strike Rate',
                        y='Runs',
                        size='Matches',
                        color='Average',
                        hover_data=['Player'],
                        color_continuous_scale='Greens',
                        height=400
                    )
                    fig.update_layout(
                        plot_bgcolor='#f5f5f0',
                        paper_bgcolor='#f5f5f0',
                        font=dict(color='#1a472a', family='Roboto Condensed'),
                        xaxis=dict(gridcolor='#d0d0c8'),
                        yaxis=dict(gridcolor='#d0d0c8'),
                        xaxis_title="Strike Rate",
                        yaxis_title="Total Runs",
                        margin=dict(l=50, r=20, t=30, b=20)
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                st.markdown("#### Top Players Profile")
                top_players = batting_stats.head(5)
                cols = st.columns(5)
                for idx, (_, player) in enumerate(top_players.iterrows()):
                    with cols[idx]:
                        player_img_path = get_player_image(player['Player'])
                        if player_img_path:
                            img_b64 = get_image_base64(player_img_path)
                            avatar_html = f'<img src="data:image/jpeg;base64,{img_b64}" style="width: 80px; height: 80px; border-radius: 50%; object-fit: cover; border: 4px solid #c4a35a;">'
                        else:
                            initials = ''.join([n[0] for n in player['Player'].split()[:2]])
                            avatar_html = f'<div class="player-avatar">{initials}</div>'
                        st.markdown(f"""
                            <div class="player-card" style="text-align: center;">
                                {avatar_html}
                                <div style="font-family: 'Roboto Condensed'; font-weight: 700; color: #1a472a; margin-top: 8px; font-size: 0.9rem;">
                                    {player['Player'][:12]}
                                </div>
                                <div style="font-size: 0.75rem; color: #666;">
                                    {int(player['Runs'])} Runs<br>
                                    SR: {player['Strike Rate']}
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
        
        with tab_bowl:
            if 'bowler' in deliveries_df.columns and 'player_dismissed' in deliveries_df.columns:
                bowling_stats = deliveries_df.groupby('bowler').agg({
                    'player_dismissed': lambda x: x.notna().sum(),
                    'ball': 'count',
                    'total_runs': 'sum',
                    'match_id': 'nunique'
                }).reset_index()
                bowling_stats.columns = ['Player', 'Wickets', 'Balls', 'Runs', 'Matches']
                bowling_stats['Overs'] = bowling_stats['Balls'] / 6
                bowling_stats['Economy'] = (bowling_stats['Runs'] / bowling_stats['Overs']).round(2)
                bowling_stats = bowling_stats[bowling_stats['Balls'] >= 300]
                bowling_stats = bowling_stats.sort_values('Wickets', ascending=False).head(15)
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("#### Top Wicket Takers")
                    
                    fig = px.bar(
                        bowling_stats.head(10),
                        x='Player',
                        y='Wickets',
                        color='Economy',
                        color_continuous_scale='Greens_r',
                        text='Wickets',
                        height=400
                    )
                    fig.update_layout(
                        plot_bgcolor='#f5f5f0',
                        paper_bgcolor='#f5f5f0',
                        font=dict(color='#1a472a', family='Roboto Condensed'),
                        xaxis=dict(gridcolor='#d0d0c8', tickangle=45),
                        yaxis=dict(gridcolor='#d0d0c8'),
                        xaxis_title="",
                        yaxis_title="Total Wickets",
                        margin=dict(l=50, r=20, t=30, b=100)
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    st.markdown("#### Bowling Performance Matrix")
                    
                    fig = px.scatter(
                        bowling_stats,
                        x='Economy',
                        y='Wickets',
                        size='Matches',
                        color='Runs',
                        hover_data=['Player'],
                        color_continuous_scale='Greens',
                        height=400
                    )
                    fig.update_layout(
                        plot_bgcolor='#f5f5f0',
                        paper_bgcolor='#f5f5f0',
                        font=dict(color='#1a472a', family='Roboto Condensed'),
                        xaxis=dict(gridcolor='#d0d0c8'),
                        yaxis=dict(gridcolor='#d0d0c8'),
                        xaxis_title="Economy Rate",
                        yaxis_title="Wickets Taken",
                        margin=dict(l=50, r=20, t=30, b=20)
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                st.markdown("#### Top Bowlers Profile")
                top_bowlers = bowling_stats.head(5)
                cols = st.columns(5)
                for idx, (_, player) in enumerate(top_bowlers.iterrows()):
                    with cols[idx]:
                        player_img_path = get_player_image(player['Player'])
                        if player_img_path:
                            img_b64 = get_image_base64(player_img_path)
                            avatar_html = f'<img src="data:image/jpeg;base64,{img_b64}" style="width: 80px; height: 80px; border-radius: 50%; object-fit: cover; border: 4px solid #8b4513;">'
                        else:
                            initials = ''.join([n[0] for n in player['Player'].split()[:2]])
                            avatar_html = f'<div class="player-avatar" style="background: linear-gradient(135deg, #8b4513 0%, #d2691e 100%);">{initials}</div>'
                        st.markdown(f"""
                            <div class="player-card" style="text-align: center;">
                                {avatar_html}
                                <div style="font-family: 'Roboto Condensed'; font-weight: 700; color: #1a472a; margin-top: 8px; font-size: 0.9rem;">
                                    {player['Player'][:12]}
                                </div>
                                <div style="font-size: 0.75rem; color: #666;">
                                    {int(player['Wickets'])} Wickets<br>
                                    Eco: {player['Economy']}
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
    else:
        st.info("Loading player statistics...")
        
        sample_batsmen = pd.DataFrame({
            'Player': ['Virat Kohli', 'Suresh Raina', 'Rohit Sharma', 'David Warner', 'Shikhar Dhawan'],
            'Runs': [5878, 5368, 5230, 5254, 5178],
            'Matches': [184, 194, 200, 150, 176],
            'Average': [38.16, 33.34, 31.31, 42.72, 34.84],
            'Strike Rate': [130.73, 137.14, 130.61, 141.54, 126.87]
        })
        
        st.markdown("#### All-Time Top Run Scorers (2008-2020)")
        
        fig = px.bar(
            sample_batsmen,
            x='Player',
            y='Runs',
            color='Strike Rate',
            text='Runs',
            color_continuous_scale='Greens',
            height=400
        )
        fig.update_layout(
            plot_bgcolor='#f5f5f0',
            paper_bgcolor='#f5f5f0',
            font=dict(color='#1a472a', family='Roboto Condensed'),
            xaxis=dict(gridcolor='#d0d0c8'),
            yaxis=dict(gridcolor='#d0d0c8'),
            xaxis_title="",
            yaxis_title="Total Runs",
            margin=dict(l=50, r=20, t=30, b=50)
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("#### Player Profiles")
        cols = st.columns(5)
        for idx, (_, player) in enumerate(sample_batsmen.iterrows()):
            with cols[idx]:
                player_img_path = get_player_image(player['Player'])
                if player_img_path:
                    img_b64 = get_image_base64(player_img_path)
                    avatar_html = f'<img src="data:image/jpeg;base64,{img_b64}" style="width: 80px; height: 80px; border-radius: 50%; object-fit: cover; border: 4px solid #c4a35a;">'
                else:
                    initials = ''.join([n[0] for n in player['Player'].split()[:2]])
                    avatar_html = f'<div class="player-avatar">{initials}</div>'
                st.markdown(f"""
                    <div class="player-card" style="text-align: center;">
                        {avatar_html}
                        <div style="font-family: 'Roboto Condensed'; font-weight: 700; color: #1a472a; margin-top: 8px; font-size: 0.9rem;">
                            {player['Player']}
                        </div>
                        <div style="font-size: 0.75rem; color: #666;">
                            {int(player['Runs'])} Runs<br>
                            SR: {player['Strike Rate']}
                        </div>
                    </div>
                """, unsafe_allow_html=True)

with tab4:
    st.markdown("### Match Center")
    
    if len(filtered_matches) > 0 and 'team1' in filtered_matches.columns:
        col_match1, col_match2 = st.columns([2, 1])
        
        with col_match2:
            filter_team = st.selectbox("Filter by Team", ["All Teams"] + all_teams)
        
        with col_match1:
            if filter_team != "All Teams":
                match_list = filtered_matches[
                    (filtered_matches['team1'] == filter_team) | 
                    (filtered_matches['team2'] == filter_team)
                ]
            else:
                match_list = filtered_matches
            
            match_display = [f"{row['date'].strftime('%d %b %Y') if pd.notna(row['date']) else 'N/A'} | {row['team1']} vs {row['team2']}" 
                           for _, row in match_list.iterrows()]
            
            if match_display:
                selected_match_display = st.selectbox("Select Match", match_display)
                selected_idx = match_display.index(selected_match_display)
                match = match_list.iloc[selected_idx]
                
                st.markdown("<br>", unsafe_allow_html=True)

                team1_logo = get_team_logo(match['team1'])
                team2_logo = get_team_logo(match['team2'])
                
                col1, col2, col3 = st.columns([2, 1, 2])
                
                with col1:
                    if team1_logo:
                        logo1_b64 = get_image_base64(team1_logo)
                        st.markdown(f"""
                            <div style="text-align: center;">
                                <img src="data:image/png;base64,{logo1_b64}" style="height: 80px; width: auto; margin-bottom: 10px;">
                                <h3 style="color: #1a472a; font-family: 'Roboto Condensed'; margin: 0;">{match['team1']}</h3>
                            </div>
                        """, unsafe_allow_html=True)
                    else:
                        team1_color = TEAM_COLORS.get(match['team1'], '#1a472a')
                        st.markdown(f"""
                            <div style="background: {team1_color}; padding: 20px; border-radius: 10px; text-align: center;">
                                <h3 style="color: white; margin: 0;">{match['team1']}</h3>
                            </div>
                        """, unsafe_allow_html=True)
                
                with col2:
                    st.markdown("""
                        <div style="text-align: center; padding: 20px;">
                            <h2 style="color: #1a472a; font-family: 'Roboto Condensed'; margin: 0;">VS</h2>
                        </div>
                    """, unsafe_allow_html=True)
                
                with col3:
                    if team2_logo:
                        logo2_b64 = get_image_base64(team2_logo)
                        st.markdown(f"""
                            <div style="text-align: center;">
                                <img src="data:image/png;base64,{logo2_b64}" style="height: 80px; width: auto; margin-bottom: 10px;">
                                <h3 style="color: #1a472a; font-family: 'Roboto Condensed'; margin: 0;">{match['team2']}</h3>
                            </div>
                        """, unsafe_allow_html=True)
                    else:
                        team2_color = TEAM_COLORS.get(match['team2'], '#1a472a')
                        st.markdown(f"""
                            <div style="background: {team2_color}; padding: 20px; border-radius: 10px; text-align: center;">
                                <h3 style="color: white; margin: 0;">{match['team2']}</h3>
                            </div>
                        """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                winner_color = TEAM_COLORS.get(match['winner'], '#00d4ff')
                
                if 'win_by_runs' in match and pd.notna(match['win_by_runs']) and match['win_by_runs'] > 0:
                    result_text = f"{match['winner']} won by {int(match['win_by_runs'])} runs"
                elif 'win_by_wickets' in match and pd.notna(match['win_by_wickets']) and match['win_by_wickets'] > 0:
                    result_text = f"{match['winner']} won by {int(match['win_by_wickets'])} wickets"
                else:
                    result_text = "No Result"
                
                st.markdown(f"""
                    <div style="background: #fff; 
                                border: 3px solid #1a472a; padding: 20px; border-radius: 8px; text-align: center;
                                box-shadow: 4px 4px 0px #c4a35a;">
                        <h2 style="color: #1a472a; font-family: 'Roboto Condensed'; margin: 0; font-size: 1.5rem;">
                            {result_text}
                        </h2>
                    </div>
                """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                col_info1, col_info2, col_info3, col_info4 = st.columns(4)
                
                with col_info1:
                    st.metric("Date", match['date'].strftime('%d %b %Y') if pd.notna(match['date']) else "N/A")

                with col_info2:
                    st.metric("Venue", match['city'] if pd.notna(match['city']) else "N/A")
                
                with col_info3:
                    if 'toss_winner' in match and pd.notna(match['toss_winner']):
                        toss_text = f"{match['toss_winner']} ({match['toss_decision']})" if pd.notna(match.get('toss_decision')) else match['toss_winner']
                    else:
                        toss_text = "N/A"
                    st.metric("Toss", toss_text)

                with col_info4:
                    if 'player_of_match' in match and pd.notna(match['player_of_match']):
                        st.metric("MVP", match['player_of_match'])
                    else:
                        st.metric("MVP", "N/A")
            else:
                st.warning("No matches found for the selected filter.")

st.sidebar.markdown("---")
