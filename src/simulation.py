import numpy as np
import pandas as pd
from dataclasses import dataclass
from typing import List, Dict

@dataclass
class SimulationConfig:
    n_games: int
    win_rate: float
    buy_in: float
    starting_bankroll: float

def get_prize_multiplier(n_samples: int) -> np.ndarray:
    """
    Generates prize multipliers based on Expresso probabilities.
    
    Probabilities:
    - 2x: 59.67%
    - 3x: 26.72%
    - 4x: 8.00%
    - 5x: 4.00%
    - 10x: 1.50%
    - 50x: 0.09%
    - 100x: 0.02%
    - 1000x: 0.001%
    """
    multipliers = [2, 3, 4, 5, 10, 50, 100, 1000]
    probs = [0.5966698, 0.2672202, 0.08, 0.04, 0.015, 0.0009, 0.0002, 0.00001]
    
    return np.random.choice(multipliers, size=n_samples, p=probs)

def run_simulation(config: SimulationConfig) -> pd.DataFrame:
    """
    Runs the Monte Carlo simulation for Expresso games.
    
    Returns a DataFrame containing game-by-game results.
    """
    # Generate all multipliers at once for efficiency
    multipliers = get_prize_multiplier(config.n_games)
    
    # Generate win/loss outcomes
    # win_rate is percentage (0-100), convert to probability (0-1)
    win_prob = config.win_rate / 100.0
    random_values = np.random.random(config.n_games)
    is_win = random_values < win_prob
    
    # Calculate costs and winnings
    # Cost is always the buy_in
    costs = np.full(config.n_games, config.buy_in)
    
    # Winnings = buy_in * multiplier if win, else 0
    winnings = np.where(is_win, config.buy_in * multipliers, 0)
    
    # Net profit for each game
    net_profit = winnings - costs
    
    # Calculate cumulative bankroll
    cumulative_profit = np.cumsum(net_profit)
    bankroll_evolution = config.starting_bankroll + cumulative_profit
    
    # Create results DataFrame
    df = pd.DataFrame({
        'game_number': np.arange(1, config.n_games + 1),
        'multiplier': multipliers,
        'is_win': is_win,
        'net_profit': net_profit,
        'bankroll': bankroll_evolution
    })
    
    return df

def calculate_stats(df: pd.DataFrame, config: SimulationConfig) -> Dict:
    """Calculates aggregate statistics from the simulation results."""
    total_profit = df['net_profit'].sum()
    final_bankroll = df['bankroll'].iloc[-1]
    roi = (total_profit / (config.n_games * config.buy_in)) * 100
    
    # Max Drawdown calculation
    # We look at the peak bankroll up to each point, and find the max drop from a peak
    running_max = df['bankroll'].cummax()
    drawdown = df['bankroll'] - running_max
    max_drawdown = drawdown.min() # This will be negative or zero
    
    # Multiplier distribution
    mult_counts = df['multiplier'].value_counts().sort_index().to_dict()
    
    return {
        'total_profit': total_profit,
        'final_bankroll': final_bankroll,
        'roi': roi,
        'max_drawdown': max_drawdown,
        'multiplier_distribution': mult_counts,
        'games_played': config.n_games
    }
