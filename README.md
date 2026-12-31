# ✊ Rock, Paper, Scissors (Python)

## Overview
A simple interactive Rock, Paper, Scissors game developed using Python. The game allows users to play against the computer, which randomly selects rock, paper, or scissors. The program compares both choices to determine the winner and displays the outcome using emojis.

## Features
- Allows users to play against the computer.
- Randomly generates the computer's choice.
- Displays player and computer selections using emojis.
- Determines the winner based on the traditional game rules.
- Identifies winning, losing and tie outcomes.
- Allows users to play multiple rounds.
- Includes input validation for invalid choices.

## Technologies Used
- **Python 3**
- **Random Module** – Generates the computer's random selection.
- **Dictionaries** – Maps game choices to their corresponding emojis.
- **Tuples** – Stores the available game choices.
- **While Loops** – Allows repeated gameplay.
- **Conditional Statements** – Determines the winner.

## Installation

1. Make sure Python 3 is installed on your computer.
2. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

3. Navigate to the project directory:

   ```bash
   cd Rock-Paper-Scissors
   ```

## How to Run the Game

Run the following command in your terminal:

```bash
python rock_paper_scissors.py
```

## How to Play

1. Run the program.
2. Enter one of the following choices:
   - `r` – Rock ✊
   - `p` – Paper ✋
   - `s` – Scissors ✌️
3. The computer randomly selects its choice.
4. The program displays both selections and announces the winner.
5. Choose whether to continue playing by entering `y` or `n`.

## Game Rules

| Player Choice | Computer Choice | Result |
|---|---|---|
| Rock ✊ | Scissors ✌️ | You win! |
| Rock ✊ | Paper ✋ | You lose! |
| Paper ✋ | Rock ✊ | You win! |
| Paper ✋ | Scissors ✌️ | You lose! |
| Scissors ✌️ | Paper ✋ | You win! |
| Scissors ✌️ | Rock ✊ | You lose! |
| Same choices | Same choices | Tie! |

## Concepts Practised
This project demonstrates fundamental Python programming concepts, including:
- Loops and iteration.
- Conditional statements (`if`, `elif`, `else`).
- User input and input validation.
- Random selection using the `random` module.
- Dictionaries and tuples.
- String formatting using f-strings.
- Basic game logic and problem-solving.

## Future Improvements
- Introduce a scoring system to track wins and losses.
- Display the overall game statistics.
- Add difficulty levels.
- Develop a graphical user interface (GUI).
- Improve the game logic by simplifying repetitive conditional statements.

---
 
**Project Type:** Beginner Python Project
