# Poker Expresso Simulator

A Monte Carlo simulation tool for "Expresso" (Spin & Go) poker tournaments, built with Python and Streamlit.

This tool allows you to visualise the variance and potential profitability of playing Expresso tournaments given a specific win rate (ITM), buy-in, and starting bankroll.

## Probabilities

The simulation uses the following probability distribution for prize multipliers (standard 3-player Expresso):

| Multiplier | Probability |
|------------|-------------|
| Multiplier | Probability |
|------------|-------------|
| 2x         | 59.667%     |
| 3x         | 26.722%     |
| 4x         | 8.000%      |
| 5x         | 4.000%      |
| 10x        | 1.500%      |
| 50x        | 0.090%      |
| 100x       | 0.020%      |
| 1000x      | 0.001%      |

## Installation

This project uses [Poetry](https://python-poetry.org/) for dependency management.

### Prerequisites
- Python 3.10 or higher
- Poetry installed

### Setup
1. Clone the repository (if applicable) or navigate to the project directory.
2. Install dependencies:
   ```bash
   poetry install
   ```
   **OR** (if not using Poetry)
   ```bash
   pip install streamlit pandas numpy plotly
   ```
   ```

3. **Run Tests** (Optional):
   ```bash
   poetry run python tests/test_mechanics.py
   ```

## Usage

### Running the Streamlit App
To start the interactive simulation dashboard:

```bash
poetry run streamlit run src/app.py
```
Or if you installed packages via pip:
```bash
streamlit run src/app.py
```

The application will open in your default web browser (usually at `http://localhost:8501`).

### Simulation Parameters
- **Number of Games**: Total tournaments to simulate.
- **Win Rate (%)**: Your estimated percentage of finishing 1st. (33.33% is break-even pre-rake). 
  - *Tip*: An edge in these games is typically 36-39%.
- **Buy-in**: Cost to enter one tournament.
- **Starting Bankroll**: Your initial capital.

## Project Structure
- `src/simulation.py`: Core logic for the Monte Carlo simulation.
- `src/app.py`: Streamlit frontend application.
- `pyproject.toml`: Project dependencies.
