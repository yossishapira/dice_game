import random

def roll_two_d6() -> tuple[int, int]:
    cube_1 = random.randint(1,6)
    cube_2 = random.randint(1,6)
    return(cube_1,cube_2)

def is_bust(score: int) -> bool:
    if score > 100:
        return True
    else:
        return False

def is_exact_100(score: int) -> bool:
    if score == 100:
        return True


def closer_to_target(a: int, b: int, target: int = 100) -> int | None:
    Player_1 = target - a
    Player_2 = target - b
    if Player_1 < Player_2 :
        return 1
    elif Player_2 < Player_1:
        return 2
    else:
        return None
    

def tie_breaker(roller) -> int:
    roller["Player_1"] += random.randint(1,6) + random.randint(1,6) 
    roller["Player_2"] += random.randint(1,6) + random.randint(1,6)
    return roller["Player_1"] ,roller["Player_2"]


    

def turn_decision(input_fn = input("Press r or p: ")) -> str:
       
            while input_fn != "r" and input_fn != "p":
                 print(input_fn)
                 input_fn = input("Press r or p: ")
        
            return input_fn


    
def play_game():
    
    players = {"Player_1":0,"Player_2":0}
    turn_decision()
    is_bust_1 = is_bust(players["Player_1"])
    is_bust_2 = is_bust(players["Player_2"])
    if is_bust_1 == True:
         pass
    if is_bust_2 == True:
         pass
    
    is_exact_100_1 = is_exact_100(players["Player_1"])
    if is_exact_100_1 == True:
         pass
    is_exact_100_2 = is_exact_100(players["Player_2"])
    if is_exact_100_2 == True:
         pass
    closer_to_target = closer_to_target(players["Player_1"],players["Player_2"])
    if closer_to_target == 1:
         return 1
    elif closer_to_target == 2:
         pass
    elif closer_to_target == None:
            pass
print(play_game())