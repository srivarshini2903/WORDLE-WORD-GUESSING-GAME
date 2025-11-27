document.addEventListener('DOMContentLoaded', () => {
    const guessInput = document.getElementById('guessInput');
    const submitGuess = document.getElementById('submitGuess');
    const resetGame = document.getElementById('resetGame');
    const resultDiv = document.getElementById('result');
    const letterBoxes = document.getElementById('letterBoxes');
    let guessesCount = 0;

    // Create letter boxes
    for (let i = 0; i < 6; i++) {
        const row = document.createElement('div');
        for (let j = 0; j < 5; j++) {
            const letterBox = document.createElement('span');
            letterBox.className = 'letterBox';
            row.appendChild(letterBox);
        }
        letterBoxes.appendChild(row);
    }

    submitGuess.addEventListener('click', async () => {
        const guess = guessInput.value.trim();
        if (guess.length === 5) {
            const response = await fetch('/guess', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ guess })
            });
            const data = await response.json();
            handleResult(data, guess);
        }
    });

    resetGame.addEventListener('click', async () => {
        const response = await fetch('/reset', {
            method: 'POST'
        });
        const data = await response.json();
        document.getElementById('clue').innerText = data.new_clue;
        resultDiv.innerHTML = '';
        guessInput.value = '';
        guessesCount = 0;
        resetLetterBoxes();
    });

    function handleResult(data, guess) {
        if (data.status === 'win') {
            resultDiv.innerHTML = 'You Win!';
        } else if (data.status === 'lose') {
            resultDiv.innerHTML = `You Lose! The word was ${data.correct_word}.`;
        } else {
            displayFeedback(guess, data.feedback);
        }
        guessesCount++;
        guessInput.value = '';
    }

    function displayFeedback(guess, feedback) {
        const rows = letterBoxes.children;
        const currentRow = rows[guessesCount];
        for (let i = 0; i < 5; i++) {
            const letterBox = currentRow.children[i];
            letterBox.innerText = guess[i];
            if (feedback[i] === 'correct') {
                letterBox.style.backgroundColor = '#6aaa64';  // Green
            } else if (feedback[i] === 'present') {
                letterBox.style.backgroundColor = '#c9b458';  // Yellow
            } else {
                letterBox.style.backgroundColor = '#787c7e';  // Grey
            }
        }
    }

    function resetLetterBoxes() {
        const rows = letterBoxes.children;
        for (let i = 0; i < rows.length; i++) {
            const currentRow = rows[i];
            for (let j = 0; j < currentRow.children.length; j++) {
                const letterBox = currentRow.children[j];
                letterBox.innerText = '';
                letterBox.style.backgroundColor = 'white';
            }
        }
    }
});
