CANDIDATES_COUNT = 5


class Candidate:
    def __init__(self, name, votes):
        self._name = name
        self._votes = votes

    def get_name(self):
        return self._name

    def set_name(self, name):
        self._name = name

    def get_votes(self):
        return self._votes

    def set_votes(self, votes):
        self._votes = votes

    def show(self, total):
        percent = self._votes / total * 100 if total else 0
        print(f"{self._name:<15} {self._votes:>5} {percent:6.2f}%")


class Elections:
    def __init__(self):
        self._candidates = []

    def set_candidates(self, candidates):
        self._candidates = list(candidates)

    def get_candidates(self):
        return self._candidates

    def add_candidate(self, candidate):
        self._candidates.append(candidate)

    def get_total(self):
        return sum(c.get_votes() for c in self._candidates)

    def winner(self):
        if not self._candidates:
            return None

        max_votes = max(c.get_votes() for c in self._candidates)
        winners = [c for c in self._candidates if c.get_votes() == max_votes]
        return winners[0] if len(winners) == 1 else None

    def show(self):
        total = self.get_total()
        for c in self._candidates:
            c.show(total)


def main():
    elections = Elections()

    for i in range(CANDIDATES_COUNT):
        while True:
            name = input(f"Прізвище кандидата {i + 1}: ").strip()
            if name:
                break
            print("Ім'я кандидата не може бути порожнім")

        while True:
            try:
                votes = int(input("Кількість голосів: "))
                if votes >= 0:
                    break
                print("Голосів не може бути менше 0")
            except ValueError:
                print("Введіть ціле число")
        elections.add_candidate(Candidate(name, votes))

    print()
    elections.show()
    winner = elections.winner()
    if winner is None:
        print("Переможця не визначено")
    else:
        print("Переможець:", winner.get_name())

    elections2 = Elections()
    elections2.set_candidates(
        [Candidate(c.get_name(), c.get_votes())
         for c in elections.get_candidates()[:3]]
    )

    print()
    for candidate in elections2.get_candidates():
        print(candidate.get_name(), candidate.get_votes())

    print()
    del elections
    del elections2


if __name__ == "__main__":
    main()