import random
import math
from search.local_search_base import LocalSearchBase

class SimulatedAnnealing(LocalSearchBase):
    def run(self, initial_state, **kwargs):
        initial_temp=kwargs.get("initial_temp",20.0)
        cooling_rate=kwargs.get("cooling_rate",0.995)
        min_temp=kwargs.get("min_temp",0.001)
        max_iter=kwargs.get("max_iter",2000)

        current_state=list(dict.fromkeys(initial_state))
        current_cost=self.evaluate(current_state)

        best_state=current_state.copy()
        best_cost=current_cost

        evaluations=[current_cost]
        states_history=[current_state.copy()]

        T=initial_temp
        iteration=0

        while T>min_temp and iteration<max_iter:
            neighbor=self.get_neighbor(current_state)
            neighbor_cost=self.evaluate(neighbor)

            delta=neighbor_cost-current_cost

            if delta<0:
                accept=True
            else:
                prob=math.exp(-delta/T) if T>0 else 0
                accept=random.random()<prob

            if accept:
                current_state=neighbor
                current_cost=neighbor_cost

                if current_cost<best_cost:
                    best_state=current_state.copy()
                    best_cost=current_cost

            evaluations.append(current_cost)
            states_history.append(current_state.copy())

            T*=cooling_rate
            iteration+=1

        return best_state, best_cost, evaluations, states_history
