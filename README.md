## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd dice-game-project
   ```

2. Set up a virtual environment (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Playing the game

To start the game, run the following command in your terminal:
```
python app.py
```

The game will be available at `http://127.0.0.1:5000/` in your browser.

## Game Rules

- The game starts with a turn number set to 1.
- Players roll a die (input between 2 and 12).
- On the first turn:
  - Rolling a 2, 3, or 12 results in a loss.
  - Rolling a 7 or 11 results in a win.
  - Any other number sets the "point" for subsequent turns.
- On subsequent turns:
  - Rolling a 7 results in a loss.
  - Rolling the point number results in a win.
  - Any other number continues the game.