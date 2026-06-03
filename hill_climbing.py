from search.local_search_base import LocalSearchBase

class HillClimbing(LocalSearchBase):
    def run(self, initial_state, **kwargs):
        max_iter = kwargs.get("max_iter", 500)

        current_state = list(dict.fromkeys(initial_state))
        current_cost = self.evaluate(current_state)

        best_state = current_state.copy()
        best_cost = current_cost

        evaluations=[current_cost]
        states_history=[current_state.copy()]

        for _ in range(max_iter):
            neighbor=self.get_neighbor(current_state)
            neighbor_cost=self.evaluate(neighbor)

            evaluations.append(neighbor_cost)
            states_history.append(neighbor.copy())

            if neighbor_cost < current_cost:
                current_state=neighbor
                current_cost=neighbor_cost

                if current_cost < best_cost:
                    best_state=current_state.copy()
                    best_cost=current_cost

        return best_state, best_cost, evaluations, states_history
