import random
from flask import Flask, render_template, request
from words import get_random_word

app = Flask(__name__)

class WordGuessingGame:
    def __init__(self):
        self.current_word, self.current_clue = get_random_word()
        self.guesses = []
        self.feedback = []
        self.max_guesses = 5
        self.is_winner = False
        self.result = None

    def make_guess(self, guess):
        if len(guess) != 5:
            return "Guess must be 5 letters long."

        if len(self.guesses) < self.max_guesses:
            self.guesses.append(guess.upper())
            feedback_row = [''] * 5

            # Generate feedback for the guess
            for i in range(5):
                if guess[i] == self.current_word[i]:
                    feedback_row[i] = 'correct'  # Green
                elif guess[i] in self.current_word:
                    feedback_row[i] = 'present'  # Yellow
                else:
                    feedback_row[i] = 'wrong'     # Grey

            self.feedback.append(feedback_row)

            if guess.upper() == self.current_word:
                self.is_winner = True
                self.result = "You Win!"

            if len(self.guesses) >= self.max_guesses and not self.is_winner:
                self.result = f"You Lose! The word was {self.current_word}."

        return None

    def reset_game(self):
        self.current_word, self.current_clue = get_random_word()
        self.guesses = []
        self.feedback = []
        self.is_winner = False
        self.result = None

# Instantiate the game
game = WordGuessingGame()

@app.route('/')
def front_page():
    return render_template('front_page.html')  # Render the front page

@app.route('/game', methods=['GET', 'POST'])
def game_page():
    global game

    if request.method == 'POST':
        if 'submit' in request.form:
            # Combine letter inputs into a single guess
            guess = ''.join(request.form.getlist('guess')).upper()
            error = game.make_guess(guess)

            if error:
                return render_template('index.html', clue=game.current_clue, guesses=game.guesses, max_guesses=game.max_guesses, feedback=game.feedback, error=error)

        if 'reset' in request.form or 'replay' in request.form:
            game.reset_game()

    return render_template('index.html', clue=game.current_clue, guesses=game.guesses, max_guesses=game.max_guesses, feedback=game.feedback, result=game.result, is_winner=game.is_winner)

if __name__ == '__main__':
    app.run(debug=True)
