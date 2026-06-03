import random

class LocalSearchBase:
    def __init__(self, world):
        self.world = world
        self.targets = world.get_targets()

    def _coverage_count(self, state):
        covered = set()
        for sx, sy in state:
            for tx, ty in self.targets:
                dist = abs(sx - tx) + abs(sy - ty)
                if dist <= self.world.sensor_range:
                    covered.add((tx, ty))
        return len(covered)

    def evaluate(self, state):
        if state is None:
            return float("inf")

        unique_state = list(dict.fromkeys(state))
        covered = self._coverage_count(unique_state)
        uncovered = len(self.targets) - covered

        cost = 10 * uncovered + 0.5 * len(unique_state)
        return cost

    def _random_valid_cell(self, excluded=None):
        if excluded is None:
            excluded=set()

        valid=[]
        for x in range(self.world.rows):
            for y in range(self.world.cols):
                if self.world.is_valid_position(x,y) and (x,y) not in excluded:
                    valid.append((x,y))

        if not valid:
            return None
        return random.choice(valid)

    def initialize_state(self):
        cells=[]
        for x in range(self.world.rows):
            for y in range(self.world.cols):
                if self.world.is_valid_position(x,y):
                    cells.append((x,y))

        random.shuffle(cells)

        k=random.randint(1, min(len(cells), self.world.max_sensors))
        return cells[:k]

    def get_neighbor(self, state):
        current=list(dict.fromkeys(state))

        if len(current)==0:
            cell=self._random_valid_cell()
            return [cell] if cell else []

        op=random.choices(["move","add","remove"],[0.5,0.3,0.2])[0]

        neighbor=current.copy()

        if op=="move":
            idx=random.randrange(len(neighbor))
            excluded=set(neighbor)
            excluded.remove(neighbor[idx])
            new_cell=self._random_valid_cell(excluded)
            if new_cell:
                neighbor[idx]=new_cell

        elif op=="add" and len(neighbor)<self.world.max_sensors:
            excluded=set(neighbor)
            new_cell=self._random_valid_cell(excluded)
            if new_cell:
                neighbor.append(new_cell)

        elif op=="remove" and len(neighbor)>1:
            idx=random.randrange(len(neighbor))
            neighbor.pop(idx)

        return neighbor
