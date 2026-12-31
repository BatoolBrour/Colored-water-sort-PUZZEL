from itertools import product
from water_sort import TUBES_NUM, TUBES_CAPACITY, COLORS_NUM
def get_abstract_state(state, selected_color):

    abstract_state = []

    for tube in state:

        abstract_tube = []

        for color in tube:

            if color == selected_color:
                abstract_tube.append("S")
            else:
                abstract_tube.append("X")

        abstract_state.append(tuple(abstract_tube))

    return tuple(abstract_state)

def generate_abstract_goal_states():

    goal_states = set()

    for selected_tube in range(TUBES_NUM):

        other_tubes = [
            i for i in range(TUBES_NUM)
            if i != selected_tube
        ]

        for lengths in product(
            range(TUBES_CAPACITY + 1),
            repeat=TUBES_NUM - 1
        ):
            other_balls = (COLORS_NUM - 1) * TUBES_CAPACITY
            if sum(lengths) != other_balls:
                continue

            state = [()] * TUBES_NUM

            state[selected_tube] = ("S",) * TUBES_CAPACITY

            for i, tube_index in enumerate(other_tubes):
                state[tube_index] = ("X",) * lengths[i]

            goal_states.add(tuple(state))

    return goal_states

def get_predecessors(state):

    predecessors = set()

    for target_index in range(TUBES_NUM):

        target_tube = state[target_index]

        if len(target_tube) == 0:
            continue

        color = target_tube[-1]

        top_count = 0

        for ball in reversed(target_tube):

            if ball == color:
                top_count += 1
            else:
                break

        for source_index in range(TUBES_NUM):

            if source_index == target_index:
                continue

            source_tube = state[source_index]

            free_space = TUBES_CAPACITY - len(source_tube)

            max_movable = min(top_count, free_space)

            for count in range(1, max_movable + 1):

                previous_target = target_tube[:-count]

                if (
                    len(previous_target) > 0
                    and previous_target[-1] != color
                ):
                    continue

                previous_source = source_tube + (color,) * count

                previous_state = list(state)

                previous_state[target_index] = previous_target
                previous_state[source_index] = previous_source

                predecessors.add(tuple(previous_state))

    return predecessors