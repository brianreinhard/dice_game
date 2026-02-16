from flask import Flask, render_template, request, redirect, url_for, session
from games.dice_game import DiceGame

app = Flask(__name__)
app.secret_key = 'dicegame_secret_key'
game = DiceGame()

@app.route('/')
def index():
    if 'game' not in session:
        session['game'] = {
            'turn': 1,
            'point': None,
            'finished': False,
            'result': ''
        }
    return render_template('dice.html', **session['game'])

@app.route('/roll', methods=['POST'])
def roll():
    dice_roll = request.form.get('dice_roll')
    
    if 'game' not in session:
        session['game'] = {
            'turn': 1,
            'point': None,
            'finished': False,
            'result': ''
        }
    
    game_state = session['game']
    
    # Validate roll
    try:
        roll_value = int(dice_roll)
        if roll_value < 2 or roll_value > 12:
            game_state['result'] = f"Error: Dice roll must be between 2 and 12. You rolled {roll_value}."
            session['game'] = game_state
            session.modified = True
            return render_template('dice.html', **game_state)
    except ValueError:
        game_state['result'] = "Error: Dice roll must be a number."
        session['game'] = game_state
        session.modified = True
        return render_template('dice.html', **game_state)
    
    # If game is finished, don't play
    if game_state['finished']:
        game_state['result'] = "Game is finished! Start a new game."
        session['game'] = game_state
        session.modified = True
        return render_template('dice.html', **game_state)
    
    # Play the turn
    if game_state['turn'] == 1:
        # First turn
        if roll_value in [2, 3, 12]:
            game_state['result'] = f"Turn {game_state['turn']}: Rolled {roll_value}. You lose!"
            game_state['finished'] = True
        elif roll_value in [7, 11]:
            game_state['result'] = f"Turn {game_state['turn']}: Rolled {roll_value}. You win!"
            game_state['finished'] = True
        else:
            game_state['point'] = roll_value
            game_state['result'] = f"Turn {game_state['turn']}: Rolled {roll_value}. Point is set to {game_state['point']}."
            game_state['turn'] += 1
    else:
        # Subsequent turns
        if roll_value == 7:
            game_state['result'] = f"Turn {game_state['turn']}: Rolled {roll_value}. You lose!"
            game_state['finished'] = True
        elif roll_value == game_state['point']:
            game_state['result'] = f"Turn {game_state['turn']}: Rolled {roll_value}. You win!"
            game_state['finished'] = True
        else:
            game_state['result'] = f"Turn {game_state['turn']}: Rolled {roll_value}. Continue playing."
            game_state['turn'] += 1
    
    session['game'] = game_state
    session.modified = True
    return render_template('dice.html', **game_state)

@app.route('/new_game', methods=['POST'])
def new_game():
    session['game'] = {
        'turn': 1,
        'point': None,
        'finished': False,
        'result': ''
    }
    session.modified = True
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)