import sys
import os
import unittest
import pandas as pd
import numpy as np

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../src'))

from simulation import SimulationConfig, run_simulation, get_prize_multiplier

class TestSimulation(unittest.TestCase):
    
    def test_multiplier_distribution(self):
        # Generate a large sample to check probabilities
        n = 100000
        multipliers = get_prize_multiplier(n)
        
        # Check if 2x is roughly 59.67%
        count_2x = np.sum(multipliers == 2)
        freq_2x = count_2x / n
        self.assertAlmostEqual(freq_2x, 0.5967, delta=0.01)
        
        # Check if 3x is roughly 26.72%
        count_3x = np.sum(multipliers == 3)
        freq_3x = count_3x / n
        self.assertAlmostEqual(freq_3x, 0.2672, delta=0.01)

    def test_simulation_run(self):
        config = SimulationConfig(
            n_games=100,
            win_rate=100.0, # Always win
            buy_in=10.0,
            starting_bankroll=1000.0
        )
        df = run_simulation(config)
        
        # If we win every game
        # Profit for one game is (multiplier * buy_in) - buy_in
        # Minimum multiplier is 2x. 
        # So min profit per game = (2 * 10) - 10 = 10.
        # Total profit should be at least 10 * 100 = 1000.
        
        total_profit = df['net_profit'].sum()
        self.assertGreaterEqual(total_profit, 1000.0)
        
        # Final bankroll check
        self.assertEqual(df['bankroll'].iloc[-1], 1000.0 + total_profit)

if __name__ == '__main__':
    unittest.main()
