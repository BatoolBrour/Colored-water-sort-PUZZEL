TUBES_NUM =6
COLORS_NUM = 5
TUBES_CAPACITY = 4
EMPTY_TUBES = 1
COLORS=["red", "green", "blue", "yellow", "purple"]
INITIAL_STATE = [  ("red", "red", "blue", "blue"),
                   ("blue","blue","green","green"),
                     ("green","green","yellow","yellow"),
                     ("yellow","yellow","purple","purple"),
                     ("purple","purple","red","red"),
                     ()]
def get_successors(state):
    successors = []
    for i in range(TUBES_NUM):
        for j in range(TUBES_NUM):
            if i==j:
                continue
            source_tube = state[i]
            target_tube = state[j]
            if len(source_tube) == 0:
                continue
            if len(target_tube) == TUBES_CAPACITY:
                continue
            color = source_tube[-1]
            if len(target_tube) > 0 and target_tube[-1] != color:
                continue
            counter = 0
            for current_color in reversed(source_tube):
                if current_color == color:
                    counter += 1
                else:
                    break

            available_space = TUBES_CAPACITY - len(target_tube)
            amount=min(counter, available_space)

            new_source = source_tube[:-amount]
            new_target = target_tube + [color] * amount

            new_state = list(state)
            new_state[i] = new_source
            new_state[j] = new_target
            new_state=tuple(new_state)
            successors.append(new_state)    

    return successors

def is_goalState(state):
    for tube in state:
        if len(tube) == 0:
            continue
        if len(tube) != TUBES_CAPACITY:
            return False
        if len(set(tube)) != 1:
            return False
    return True

