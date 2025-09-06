import tkinter as tk
window=tk.Tk()
game=tk.Label(text="Tic-Tac-Toe")
game.pack()
text_box=tk.Text()
text_box.pack()

board=[" "for _ in range(9)]
def print_board():
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("---+----+---")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("---+----+---")
    print(f"{board[6]} | {board[7]} | {board[8]}")

def get_move(player):
    while True:
        move=int(input(f"Player{player},Enter position(1-9)"))-1
        if move<0 or move>9:
          print("Choose a number 1-9")
        elif board[move]!="  ":
            print("Spot is booked")
        else:
            return move
        player="X"
        move=get_move
        board[move]=player
        print_board()
def check_winner(player):
    combo=[(0,1,2),(3,4,5),(6,7,8),
           (0,3,6),(1,4,7),(2,5,8),
           (0,4,8),(2,4,6)]
    for a,b,c in combo:
        if board[a]==player and board[b]==player and board[c]==player:
            return True
    return False
current="X"
for turn in range(9):
    print_board()
    move=get_move(current)
    board[move]=current
    if check_winner(current):
        print_board()
        print(f"Player {current} is winner")
        break
    current="O" if current=="X" else "X"
else:
    print_board()
    print("Match draw")

root=tk.TK()

root.after()   
window.mainloop()# TIsoftskillsproject
