class IPLClub:
    # Class variable to keep track of the total amount spent by the club
    total_amount_spent = 0

    def __init__(self, serial_number, Name_of_the_player, amount_paid):
        # Instance variables
        self.serial_number = serial_number
        self.Name_of_the_player = Name_of_the_player
        self.amount_paid = amount_paid
        
        # Adding the current player's price to the class variable (total club expenditure)
        IPLClub.total_amount_spent += self.amount_paid

    def player_info(self):
        """Optional method to display individual player details"""
        print(f"S.No: {self.serial_number} | Player: {self.Name_of_the_player} | Amount: {self.amount_paid}")

    @classmethod
    def Display(cls):
        """Method to display the total amount spent by the club"""
        print("-" * 30)
        print(f"TOTAL AMOUNT SPENT BY CLUB: {cls.total_amount_spent}")
        print("-" * 30)


# Creating instances (buying players)
player1 = IPLClub(1, "MS Dhoni", 120000000)
player2 = IPLClub(2, "Virat Kohli", 150000000)
player3 = IPLClub(3, "Rohit Sharma", 160000000)

# Displaying individual player information
player1.player_info()
player2.player_info()
player3.player_info()

IPLClub.Display()