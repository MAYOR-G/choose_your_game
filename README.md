# Choose Your Game

This is a simple text-based adventure game written in Python. Players make choices that lead them down different paths and outcomes.

## How to Play

1. Run the `choose_your_game.py` file.
2. Enter your name when prompted.
3. Decide if you want to play the game.
4. Make choices at each step to determine your fate!

## Game Flow

```mermaid
graph TD
    A[Start] --> B{Enter Name}
    B --> C{Do you want to play?}
    C -- No --> D[Goodbye!]
    C -- Yes --> E{Crossroad: Left or Right?}
    E -- Right --> F[Fell into a hole. Game Over.]
    E -- Left --> G{Lake: Swim or Wait?}
    G -- Swim --> H[Attacked by trout. Game Over.]
    G -- Wait --> I{Island: Red, Yellow, or Blue Door?}
    I -- Red --> J[Burned by fire. Game Over.]
    I -- Blue --> K[Eaten by beasts. Game Over.]
    I -- Yellow --> L[Found the treasure! You Win!]
    I -- Other --> M[Door doesn't exist. Game Over.]
```

## Example Gameplay

```
Enter name: Cline
Hello, Cline! welcome to the game.
Do you want to play? (yes/no): yes
you are at a crossroad, do you want to go left or right? left
you have come to a lake, do you want to swim across or wait for a boat? (swim/wait) wait
you arrive at the island unharmed. there is a house with 3 doors. one red, one yellow and one blue. which colour do you choose? yellow
you found the treasure! you win!
