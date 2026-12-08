import sqlite3

def show_menu (): 
    print("1. show all games")
    print("2. search games by title")
    print("3. sort games by rating")
    print("0. exit")

def get_games(): 
   connection = sqlite3.connect("games.db")
   cursor = connection.cursor()

   cursor.execute("SELECT * FROM games")

   games = cursor.fetchall()
   connection.close()
   

   for game in games:
      print (f" {game[1]}, {game[2]}, {game[5]}")


def search_games():

   title = input("Enter the title: ")

   connection = sqlite3.connect("games.db")
   cursor = connection.cursor()

   cursor.execute("SELECT * FROM games WHERE title LIKE ?", (f"%{title}%",))
   games = cursor.fetchall()
   connection.close()

   for game in games:
         print (f" {game[1]}, {game[2]}, {game[5]}")
   

def sort_games_by_rating():
   connection = sqlite3.connect("games.db")
   cursor = connection.cursor()

   cursor.execute("SELECT * FROM games ORDER BY rating DESC")
   games = cursor.fetchall()
   connection.close()

   for game in games:
      print (f" {game[1]}, {game[2]}, {game[5]}")

def main (): 
    while True: 
        show_menu()
        choice = input("choose an option: ")

        match choice:
         case "1":
            print("showing all games...")
            get_games()
         case "2":
            print("searching for a game...")
            search_games()
         case "3":
            print("sorting games by rating...")
            sort_games_by_rating()
         case "0": 
            print("goodbye")
            break

         case _: 
            print("invalid option, please try again")   
            


main()