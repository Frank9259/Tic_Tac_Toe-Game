
from random import randrange

board = [
    [1, 2, 3],
    [4, 'X', 6],
    [7, 8, 9]
]

def display_board(board):
    # The function accepts one parameter containing the board's current status
    # and prints it out to the console.
    print("+-------+-------+-------+")
    for row in range(3):
        print("|       |       |       |")
        print(f"|  {board[row][0]}    |  {board[row][1]}    |  {board[row][2]}    |")
        print("|       |       |       |")
        print("+-------+-------+-------+")

def enter_move(board):
    # The function accepts the board's current status, asks the user about their move
    valid_move = False
    while not valid_move:
        user_move = input("Enter your move (1-9):")
        # Check if the move is a valid single digit string
        if len(user_move) == 1 and '1' <= user_move <= '9':
            # Convert string to integer and calculate board indices
            move = int(user_move) - 1 
            row = move // 3
            col = move % 3
            
            # Check if the square is free (it will be an integer, not 'X' or 'O')
            if board[row][col] not in ['X', 'O']:
                board[row][col] = 'O'
                valid_move = True
            else:
                print("That square is already occupied! Try again.")
        else:
            print("Invalid input! Please enter a number between 1 and 9.")        

def make_list_of_free_fields(board):
    # The function browses the board and builds a list of all the free squares; 
    # the list consists of tuples, while each tuple is a pair of row and column numbers.
    free_fields = []
    for row in range(3):
        for column in range(3):
            # If the square is not an 'X' or 'O', it's an available digit
            if board[row][column] not in ['X', 'O']:
                free_fields.append((row, column))
    return free_fields

def victory_for(board, sign):
    # The function analyzes the board's status in order to check if 
    # the player using 'O's or 'X's has won the game
    # Check rows
    for row in range(3):
        if board[row][0] == sign and board[row][1] == sign and board[row][2] == sign:
            return True
            
    # Check columns
    for column in range(3):
        if board[0][column] == sign and board[1][column] == sign and board[2][column] == sign:
            return True
            
    # Check diagonals
    if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign:
        return True
    if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
        return True
        
    return False

def draw_move(board):
    # The function draws the computer's move and updates the board.
    free_fields = make_list_of_free_fields(board)
    
    if len(free_fields) > 0:
        # Uses randrange to pick a random index from our list of free fields
        random_index = randrange(len(free_fields))
        
        # Extract the row and column from the randomly chosen tuple
        row, column = free_fields[random_index]
        
        # Place the computer's 'X'
        board[row][column] = 'X'

display_board(board)

# Start the infinite game loop
while True:
    # 1. User's Turn
    enter_move(board)
    display_board(board)
    if victory_for(board, 'O'):
        print("You won!")
        break
        
    # Check for a tie
    if len(make_list_of_free_fields(board)) == 0:
        print("It's a tie!")
        break

    # 2. Computer's Turn
    print("Computer's turn:")
    draw_move(board)
    display_board(board)
    if victory_for(board, 'X'):
        print("The computer won!")
        break
        
    # Check for a tie
    if len(make_list_of_free_fields(board)) == 0:
        print("It's a tie!")
        break