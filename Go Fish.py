# TASMIYA FATHIMA - 64240035
# MINI PROJECT - 2

# RESOURCES:
# https://www.geeksforgeeks.org/enumerate-in-python/
# https://www.geeksforgeeks.org/tkinter-optionmenu-widget/
# https://www.geeksforgeeks.org/python-after-method-in-tkinter/
# https://www.geeksforgeeks.org/using-lambda-in-gui-programs-in-python/?ref=ml_lbp
# https://stackoverflow.com/questions/34667710/pattern-matching-tkinter-child-widgets-winfo-children-to-determine-type

from tkinter import *
from tkinter import ttk
import random
from tkinter import messagebox

class GoFish:
    def __init__(self,root):
        self.root = root
        self.root.title("Go Fish - First to Empty Hands Wins")  
        self.root.geometry("400x350+400+30")
        
        # GUI
        self.root.grid_rowconfigure((0,1,2), weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        self.top_frame = Frame(root)
        self.middle_frame = Frame(root)
        self.bottom_frame = Frame(root)
        self.top_frame.grid(row=0, columnspan=1)
        self.middle_frame.grid(row=1, columnspan=1)
        self.bottom_frame.grid(row=2, columnspan=1)

        # Ranks and Suits
        self.ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        self.suits = ['♠', '♣', '♥', '♦']

        # data
        self.deck = []
        self.player1 = []
        self.player2 = []
        self.player1_pairs = 0
        self.player2_pairs = 0
        self.current_turn = 1  # 1 = player1, 2 = player2

        #label for the players' hands
        Label(self.top_frame, text="Player 1's Hand:",  fg="blue", font=("helvetica", 12, "bold")).grid(row=0, column=0, columnspan=13)
        Label(self.middle_frame, text="Player 2's Hand:",  fg="black", font=("helvetica", 12, "bold")).grid(row=0, column=0, columnspan=13)

        #label for players pairs:
        self.player1_score_label = Label(self.top_frame, text="Player 1 Pairs: 0", font=("helvetica", 10))
        self.player1_score_label.grid(row=1, column=0, columnspan=13)

        self.player2_score_label = Label(self.middle_frame, text="Player 2 Pairs: 0", font=("helvetica", 10))
        self.player2_score_label.grid(row=1, column=0, columnspan=13)

        # Dynamic Turn Label
        self.turn_label = Label(self.bottom_frame, text="Player 1's turn - select rank to ask for:", fg="blue", font=("helvetica", 11))
        self.turn_label.grid(row=0, column=0, columnspan=3)

        Label(self.bottom_frame, text="Ask for: ").grid(row=1, column=0, padx=2, pady=2, sticky="e")

        # Create OptionMenu
        self.selected_rank = StringVar()   # Create stringvar for optionmenu
        self.selected_rank.set(self.ranks[0])  # default to the first rank

        self.rank_menu = OptionMenu(self.bottom_frame, self.selected_rank, *self.ranks)
        self.rank_menu.grid(row=1, column=1, padx=2, pady=2)

        # Ask button
        self.ask = Button(self.bottom_frame, text="Ask", command=self.ask_button)
        self.ask.grid(row=1, column=2, padx=2, pady=2)

        # show opp button
        self.opp = Button(self.bottom_frame, text="Show Opponent's Cards", command=self.show_opp_cards)
        self.opp.grid(row=2, column=0, pady=5, padx=5, columnspan=3)
    
        self.build_deck()
        self.seven_cards()
        self.display_cards_player1()
        self.display_cards_player2()
        self.count_pairs1_and_del()
        self.count_pairs2_and_del()
        self.update_optionmenu()

    # making a deck that contains every card and shuffling the order
    def build_deck(self):
        self.deck = [rank + suit for rank in self.ranks for suit in self.suits]
        random.shuffle(self.deck)

    # 7 cards for each player
    def seven_cards(self):
        for i in range(7):
            self.player1.append(self.deck.pop()) #from the list of deck we are taking the last one and adding it to the players
            self.player2.append(self.deck.pop())

    # displaying the cards for player 1
    def display_cards_player1(self):
        if self.current_turn == 1:
            for index, card in enumerate(self.player1):  #getting the index too coz we wanna keep the columns aligned and as cards get added or removed it reflects.
                Button(self.top_frame, text=card, command=lambda c=card: self.player1_card_buttons(c) , width=6, height=1).grid(row=1, column=index, padx=2)
        else:
            self.show_label_player1() #incase it isnt player 1's turn then it should be hidden with that emoji label

    # checking the pairs in the list of player1 cards and then getting the index so that i can del those cards later and then updating the score of pairs and also displying those cards
    def count_pairs1_and_del(self):
        rank_count ={}
        index_of_rank ={}

        for index, card in enumerate(self.player1): 
            rank = card[:-1]
            if rank in rank_count:
                rank_count[rank] += 1
                index_of_rank[rank].append(index)
            else:
                rank_count[rank]=1
                index_of_rank[rank] = [index]

        indices_to_del=[]
        for rank, count in rank_count.items(): #counting pairs and then deleting it
            if count>=2:
                self.player1_pairs += count//2
                indices_to_del.extend(index_of_rank[rank][:2])

        for i in sorted(indices_to_del, reverse=True):     #reverse=True is basically to delete bigger indexes first then smaller 
            self.player1.pop(i)

# okay so after this i need to update the buttons right, like i need to create new buttons with the pairs deleted and since tkinter 
# doesnt update the button as the list changes imma do it manually.
# to do that i thought ill just delete the whole frame and make the buttons with everyhting new hehe

        #recreating the top_frame

        self.top_frame.destroy()   # destroying the whole frame itself
        self.top_frame = Frame(self.root) #creating the frame again
        self.top_frame.grid(row=0, columnspan=1)   
        Label(self.top_frame, text="Player 1's Hand:",  fg="blue", font=("helvetica", 12, "bold")).grid(row=0, column=0, columnspan=13) # adding the label 
        self.player1_score_label= Label(self.top_frame, text=f"Player 1's Pairs: {self.player1_pairs}") # Update the score label for player 1
        self.player1_score_label.grid(row=2, column=0, columnspan=13)
        self.display_cards_player1()     # redraw the updated cards

    # dislaying the cards for player 2      
    def display_cards_player2(self):
        if self.current_turn == 2:    
            for index, card in enumerate(self.player2): #getting the index too coz we wanna keep the columns aligned and as cards get added or removed it reflects.
                Button(self.middle_frame, text=card, command=lambda c=card: self.player2_card_buttons(c) , width=6, height=1).grid(row=1, column=index, padx=2)
        else:
            self.show_label_player2() #incase it isnt player 2's turn then it should be hidden with that emoji label
    
    # checking the pairs in the list of player2 cards and then getting the index so that i can del those cards later and then updating the score of pairs and also diaplying those cards
    def count_pairs2_and_del(self):
        rank_count ={}
        index_of_rank ={}
        for index, card in enumerate(self.player2):
            rank = card[:-1]
            if rank in rank_count:
                rank_count[rank] += 1
                index_of_rank[rank].append(index)
            else:
                rank_count[rank]=1
                index_of_rank[rank] = [index]

        indices_to_del=[]
        for rank, count in rank_count.items():  #counting pairs and then deleting it
            if count>=2:
                self.player2_pairs += count//2
                indices_to_del.extend(index_of_rank[rank][:2])

        for i in sorted(indices_to_del, reverse=True):     #reverse=True is basically to delete bigger indexes first then smaller 
            self.player2.pop(i)

# okay so after this i need to update the buttons right, like i need to create new buttons with the pairs deleted and since tkinter 
# doesnt update the button as the list changes imma do it manually.
# to do that i thought ill just delete the whole frame and make the buttons with everyhting new 

        #recreating the middle_frame

        self.middle_frame.destroy()   # destroying the whole frame itself
        self.middle_frame = Frame(self.root)
        self.middle_frame.grid(row=1, columnspan=1)   
        Label(self.middle_frame, text="Player 2's Hand:",  fg="black", font=("helvetica", 12, "bold")).grid(row=0, column=0, columnspan=13) # adding the label   
        self.player2_score_label= Label(self.middle_frame, text=f"Player 2's Pairs: {self.player2_pairs}") # Update the score label for player 2
        self.player2_score_label.grid(row=2, column=0, columnspan=13)
        self.display_cards_player2()     # redraw the updated cards   

    # so updating the option menu well more like creating a new option menu as the game goes on and the cards change
    def update_optionmenu(self):
        if self.current_turn==1:
            player_hand = self.player1
        else:
            player_hand = self.player2

        player_ranks = []

        for card in player_hand:
            rank=card[:-1]
            if rank not in player_ranks:   
                player_ranks.append(rank)
        if player_ranks:
            self.rank_menu.destroy()  # del the old one, now idky but indtead of updating the option menu i personally prefer to recreate it..just like i re did the other things earlier
            self.rank_menu = OptionMenu(self.bottom_frame, self.selected_rank, *player_ranks)
            self.rank_menu.grid(row=1, column=1, pady=5, padx=5)

            if player_ranks:
                self.selected_rank.set(player_ranks[0])
            else:
                self.selected_rank.set('')
        else:
            self.selected_rank.set('')

    # the ask button
    def ask_button(self):
        optionmenu_value = self.selected_rank.get()
        self.count_pairs1_and_del() # auto-pair any existing pairs before handling the ask buton
        self.count_pairs2_and_del()
        
        self.player1_score_label.config(text=f"Player 1 Pairs: {self.player1_pairs}") # update pairs labels immediately
        self.player2_score_label.config(text=f"Player 2 Pairs: {self.player2_pairs}")

        optionmenu_value = self.selected_rank.get()
        
        self.count_pairs1_and_del()  # auto-pair 
        self.count_pairs2_and_del()

        # determine current and opponent hands
        if self.current_turn == 1:
            current_player = self.player1
            opponent_player = self.player2
        else:
            current_player = self.player2
            opponent_player = self.player1

        # check for matches in opponent's hand
        matching_cards = [card for card in opponent_player if card[:-1] == optionmenu_value]
        switch_turn = False
        if matching_cards:
            for card in matching_cards: # transfer all matching cards
                current_player.append(card)
                opponent_player.remove(card)
            if self.current_turn == 1: # count pairs 
                self.count_pairs1_and_del()
            else:
                self.count_pairs2_and_del()
        else:
            # Go Fish: draw from deck
            if self.deck:
                drawn_card = self.deck.pop()
                current_player.append(drawn_card)
                # count pairs
                before_pairs = self.player1_pairs if self.current_turn==1 else self.player2_pairs
                if self.current_turn == 1:
                    self.count_pairs1_and_del()
                else:
                    self.count_pairs2_and_del()
                # switch only if no new pair formed and not matching request
                if drawn_card[:-1] != optionmenu_value and ((self.current_turn==1 and self.player1_pairs==before_pairs) or (self.current_turn==2 and self.player2_pairs==before_pairs)):
                    switch_turn = True
            else:
                # deck empty->>>> always switch 
                switch_turn = True

        if switch_turn:
            self.current_turn = 2 if self.current_turn == 1 else 1

        # update dynamic turn label
        if self.current_turn == 1:
            self.turn_label.config(text="Player 1's turn - select rank to ask for:")
        else:
            self.turn_label.config(text="Player 2's turn - select rank to ask for:")

        self.count_pairs1_and_del()
        self.count_pairs2_and_del()
        self.update_optionmenu()
        if not self.player1 or not self.player2:  # Check if either player has no cards left
            self.end_game()
        
    # end game if either of the player has no cards left
    def end_game(self):
        text = ""
        winner = ""
        if not self.player1:
            text = "Player 1 has no cards left!!"
        elif not self.player2:
            text = "Player 2 has no cards left!!"
        
        if not self.player1 or not self.player2:  # Check if either player has no cards left
            if self.player1_pairs > self.player2_pairs:
                winner = "Player 1 Wins!"
            elif self.player2_pairs > self.player1_pairs:
                winner = "Player 2 Wins!"
            else:
                winner = "It is A Tie!"
            
        message = f"{text}\n\n Player 1 pairs: {self.player1_pairs}\n Player 2 pairs: {self.player2_pairs}\n\n {winner}" # using the messagebox to display game over
        messagebox.showinfo("Game Over", message=message)

    # functionality of the cards (buttons) for player 1
    def player1_card_buttons(self, card_value):
        rank = card_value[:-1]
        self.selected_rank.set(rank)

    # functionality of the cards (buttons) for player 2
    def player2_card_buttons(self, card_value):
        rank = card_value[:-1]
        self.selected_rank.set(rank)

    def show_label_player1(self):
        # Ungrid any remaining buttons (if any) in player 1's hand
        for widget in self.top_frame.winfo_children():
            widget.grid_forget()     # Remove all widgets from the top frame

        Label(self.top_frame, text="Player 1's Hand:",  fg="blue", font=("helvetica", 12, "bold")).grid(row=0, column=0, columnspan=13)

        # Re grid the emoji labels for player 1's cards
        for index in range(len(self.player1)):
            Label(self.top_frame, text="🂠", width=6, height=1).grid(row=1, column=index, padx=2)

        # Re add the score label for player 1
        self.player1_score_label = Label(self.top_frame, text=f"Player 1's Pairs: {self.player1_pairs}")
        self.player1_score_label.grid(row=2, column=0, columnspan=13)

    def show_label_player2(self):
        # Ungrid any remaining buttons (if any) in player 2's hand
        for widget in self.middle_frame.winfo_children():
            widget.grid_forget()  # Remove all widgets from the middle frame

        Label(self.middle_frame, text="Player 2's Hand:",  fg="black", font=("helvetica", 12, "bold")).grid(row=0, column=0, columnspan=13)

        # Re grid the emoji labels for player 2's cards
        for index in range(len(self.player2)):
            Label(self.middle_frame, text="🂠", width=6, height=1).grid(row=1, column=index, padx=2)

        # Re add the score label for player 2
        self.player2_score_label = Label(self.middle_frame, text=f"Player 2's Pairs: {self.player2_pairs}")
        self.player2_score_label.grid(row=2, column=0, columnspan=13)

    def show_opp_cards(self):
        if self.current_turn == 1:
            # Show Player 2's cards as Buttons
            for widget in self.middle_frame.winfo_children():
                widget.destroy() # destroying the frame again

            Label(self.middle_frame, text="Player 2's Hand:",  fg="black", font=("helvetica", 12, "bold")).grid(row=0, column=0, columnspan=13)

            for index, card in enumerate(self.player2):
                Button(self.middle_frame, text=card, command=lambda c=card: self.player2_card_buttons(c), width=6, height=1).grid(row=1, column=index, padx=2)
            self.player2_score_label= Label(self.middle_frame, text=f"Player 2's Pairs: {self.player2_pairs}") # Update the score label for player 2
            self.player2_score_label.grid(row=2, column=0, columnspan=13)
            
            # After 3 seconds, hide them again
            self.middle_frame.after(3000, self.show_label_player2)

        elif self.current_turn == 2:
            # Show Player 1's cards as Buttons
            for widget in self.top_frame.winfo_children():
                widget.destroy() # destroying the frame again

            Label(self.top_frame, text="Player 1's Hand:",  fg="blue", font=("helvetica", 12, "bold")).grid(row=0, column=0, columnspan=13)
            
            for index, card in enumerate(self.player1):
                Button(self.top_frame, text=card, command=lambda c=card: self.player1_card_buttons(c), width=6, height=1).grid(row=1, column=index, padx=2)
            self.player1_score_label= Label(self.top_frame, text=f"Player 1's Pairs: {self.player1_pairs}") # Update the score label for player 1
            self.player1_score_label.grid(row=2, column=0, columnspan=13)
            
            # After 3 seconds, hide them again
            self.top_frame.after(3000, self.show_label_player1)

if __name__=="__main__":
    root = Tk()
    app = GoFish(root)
    root.mainloop()
