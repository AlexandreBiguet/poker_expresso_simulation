import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from simulation import SimulationConfig, run_simulation, calculate_stats

st.set_page_config(
    page_title="Poker Expresso Simulator",
    page_icon="♠️",
    layout="wide"
)

st.title("🎰 Poker Expresso Simulator")
st.markdown("""
Simulate your expected results in Expresso/Spin & Go tournaments.
Adjust the parameters in the sidebar to match your limits and edge.
""")

# Sidebar Configuration
st.sidebar.header("Simulation Parameters")

n_games = st.sidebar.number_input(
    "Number of Games", 
    min_value=100, 
    max_value=1000000, 
    value=10000, 
    step=100,
    help="How many tournaments to simulate."
)

win_rate = st.sidebar.slider(
    "Win Rate (%)", 
    min_value=25.0, 
    max_value=45.0, 
    value=36.0, 
    step=0.1,
    help="Your estimated win percentage (ITM). Neutral EV is usually around 35-36% depending on rake."
)

# Rake consideration note
st.sidebar.info(f"Note: In a 3-handed game, 33.33% is break-even before rake. With standard 7% rake, you typically need ~35.8% to break even.")

buy_in = st.sidebar.number_input(
    "Buy-in Amount (€/$)", 
    min_value=0.25, 
    max_value=1000.0, 
    value=10.0,
    step=0.25
)

starting_bankroll = st.sidebar.number_input(
    "Starting Bankroll (€/$)", 
    min_value=1, 
    max_value=1000000, 
    value=1000,
    step=10
)

if st.sidebar.button("Run Simulation", type="primary"):
    with st.spinner("Running simulation..."):
        config = SimulationConfig(
            n_games=int(n_games),
            win_rate=win_rate,
            buy_in=buy_in,
            starting_bankroll=starting_bankroll
        )
        
        # Run simulation
        df = run_simulation(config)
        stats = calculate_stats(df, config)
        
        # Display Key Metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="Total Profit", 
                value=f"{stats['total_profit']:.2f}",
                delta=f"{stats['roi']:.2f}% ROI"
            )
            
        with col2:
            st.metric(
                label="Final Bankroll", 
                value=f"{stats['final_bankroll']:.2f}"
            )
            
        with col3:
            st.metric(
                label="Max Drawdown", 
                value=f"{stats['max_drawdown']:.2f}",
                delta_color="inverse"
            )
        
        with col4:
            games_played = stats['games_played']
            st.metric(label="Games Played", value=f"{games_played:,}")

        # Bankroll Evolution Chart
        st.subheader("Bankroll Evolution")
        
        # Downsample for plotting if too many points
        plot_df = df
        if len(df) > 5000:
            plot_df = df.iloc[::len(df)//5000]
            
        fig = px.line(
            plot_df, 
            x='game_number', 
            y='bankroll',
            title='Bankroll over Time',
            labels={'game_number': 'Game Number', 'bankroll': 'Bankroll'}
        )
        # Add a horizontal line for starting bankroll
        fig.add_hline(y=starting_bankroll, line_dash="dash", line_color="gray", annotation_text="Start")
        st.plotly_chart(fig, use_container_width=True)
        
        # Multiplier Distribution
        st.subheader("Multiplier Distribution")
        
        mult_dist = stats['multiplier_distribution']
        mult_df = pd.DataFrame({
            'Multiplier': [f"{k}x" for k in mult_dist.keys()],
            'Count': list(mult_dist.values()),
            'Frequency (%)': [count/config.n_games*100 for count in mult_dist.values()]
        })
        
        col_chart, col_table = st.columns([2, 1])
        
        with col_chart:
            fig_bar = px.bar(
                mult_df, 
                x='Multiplier', 
                y='Count',
                text='Count',
                title='Multiplier Frequencies'
            )
            st.plotly_chart(fig_bar, use_container_width=True)
            
        with col_table:
            st.dataframe(
                mult_df.style.format({'Frequency (%)': '{:.4f}%'}),
                hide_index=True,
                use_container_width=True
            )
            
        # Raw Data (optional)
        with st.expander("View Raw Data (First 100 & Last 100 games)"):
            st.dataframe(pd.concat([df.head(100), df.tail(100)]))

else:
    st.info("👈 Set your parameters in the sidebar and click 'Run Simulation' to start!")
