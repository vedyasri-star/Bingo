import random

def generate_card():
    card = []
    b = random.sample(range(1,16),5)
    i = random.sample(range(16,31),5)
    n = random.sample(range(31, 46), 5)
    g = random.sample(range(46, 61), 5)
    o = random.sample(range(61, 76), 5)

    for row in range(5):
        card.append([b[row],i[row], n[row], g[row], o[row]])

    card[2][2] = "FREE"

    return card

def print_card(card):
    print(" B    I    N    G    O")
    print("-" * 25)
    for row in card:
        for column in row:
            print(f"{str(column):<5}", end="")
        print()


def draw_number(drawn_numbers):
    number = random.randint(1,75)

    while number in drawn_numbers:
        number = random.randint(1,75)
    return number

def mark_card(card,number):

    for row in range(len(card)):
        for column in range(len(card)):
            if card[row][column] == number:
                card[row][column] = "X"
                return True
    
    return False

def check_bingo(card):
    # checking row
    for row in card:
        bingo = True
        for col in row:
            if col not in ["X","FREE"]:
                bingo = False
        if bingo == True:
            return True
    # columns 
    for col in range(5):
        bingo = True
        for row in card:
            if row[col] not in ["X","FREE"]:
                bingo = False
        if bingo == True:
            return True
        
    # diagonal 1
    bingo = True
    for i in range(5):
        if card[i][i] not in ["X","FREE"]:
            bingo = False
    if bingo == True:
        return True
    
    bingo = True
    for i in range(5):
        if card[i][4 - i] not in ["X","FREE"]:
            bingo = False
    if bingo == True:
        return True
    
        


    


print(f"{20 * "="} Welcome to BINGO ! {20 * "="}")

print("Generating a card for you ...")
print(40 * "*")


card = generate_card()

print_card(card)

drawn_numbers = []
while True:
    print("Press ENTER to start next round !")
    input("")
    number = draw_number(drawn_numbers)
    drawn_numbers.append(number)
    marked = mark_card(card,number)
    if marked == True:
        print(f"Lucky {number} ! ")
        print("You got the number !")
        print_card(card)
        bingo = check_bingo(card)
        if bingo == True:
            print("BINGO !")
            break
    else:
        print(f"Number : {number} doesn't exist on your card !")

    if len(drawn_numbers) >= 75:
        print("You couldn't win ! ")
        break

# 2 player game
import random

def generate_card():
    card = []
    b = random.sample(range(1,16),5)
    i = random.sample(range(16,31),5)
    n = random.sample(range(31, 46), 5)
    g = random.sample(range(46, 61), 5)
    o = random.sample(range(61, 76), 5)

    for row in range(5):
        card.append([b[row], i[row], n[row], g[row], o[row]])

    card[2][2] = "FREE"
    return card


def print_card(card, player):
    print("\nPlayer", player, "CARD")
    print("B  I  N  G  O")
    print("---------------------")

    for row in card:
        print(row)


def draw_number(drawn):
    number = random.randint(1, 75)
    while number in drawn:
        number = random.randint(1, 75)
    return number


def mark_card(card, number):
    for r in range(5):
        for c in range(5):
            if card[r][c] == number:
                card[r][c] = "X"


def check_bingo(card):

    # rows
    for row in card:
        if row.count("X") + row.count("FREE") == 5:
            return True

    # columns
    for c in range(5):
        count = 0
        for r in range(5):
            if card[r][c] in ["X", "FREE"]:
                count += 1
        if count == 5:
            return True

    # diagonal 1
    count = 0
    for i in range(5):
        if card[i][i] in ["X", "FREE"]:
            count += 1
    if count == 5:
        return True

    # diagonal 2
    count = 0
    for i in range(5):
        if card[i][4-i] in ["X", "FREE"]:
            count += 1
    if count == 5:
        return True

    return False

print("=== BINGO GAME ===")

card1 = generate_card()
card2 = generate_card()

drawn_numbers = []

while True:
    input("\nPress ENTER to draw number...")

    number = draw_number(drawn_numbers)
    drawn_numbers.append(number)

    print("\nNumber drawn:", number)

    mark_card(card1, number)
    mark_card(card2, number)

    print_card(card1, 1)
    print_card(card2, 2)

    if check_bingo(card1):
        print("\nPLAYER 1 WINS!")
        break

    if check_bingo(card2):
        print("\nPLAYER 2 WINS!")
        break

    if len(drawn_numbers) == 75:
        print("No winner.")
        break