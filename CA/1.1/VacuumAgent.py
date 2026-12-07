
class VacuumCleanerAgent:

    def __init__(self, room_a, room_b, location):
        self.environment = {
            'A': room_a,
            'B': room_b
        }

        self.location = location
        self.performance = 0
        self.moves = 0
        self.cleaning_actions = 0

    def perceive(self):
        return self.location, self.environment[self.location]

    def act(self):
        location, status = self.perceive()

        if status == 'DIRTY':
            print(f"Room {location} is DIRTY.")
            print("Action: SUCK")

            self.environment[location] = 'CLEAN'
            self.performance += 10
            self.cleaning_actions += 1

        elif location == 'A':
            print("Room A is CLEAN.")
            print("Action: MOVE RIGHT")

            self.location = 'B'
            self.performance -= 1
            self.moves += 1

        elif location == 'B':
            print("Room B is CLEAN.")
            print("Action: MOVE LEFT")

            self.location = 'A'
            self.performance -= 1
            self.moves += 1

    def run(self):
        print("\n--- VACUUM CLEANER AGENT ---")

        while 'DIRTY' in self.environment.values():
            self.act()

        print("\n--- FINAL RESULTS ---")
        print("Room A:", self.environment['A'])
        print("Room B:", self.environment['B'])
        print("Final Location:", self.location)
        print("Cleaning Actions:", self.cleaning_actions)
        print("Movement Actions:", self.moves)
        print("Performance Score:", self.performance)
        print("Environment Status: CLEAN")


print("Enter Room Status (CLEAN/DIRTY)")

room_a = input("Room A: ").strip().upper()
room_b = input("Room B: ").strip().upper()

if room_a not in ['CLEAN', 'DIRTY'] or room_b not in ['CLEAN', 'DIRTY']:
    print("Invalid input! Enter CLEAN or DIRTY.")
else:
    start = input("Enter starting location (A/B): ").strip().upper()

    if start not in ['A', 'B']:
        print("Invalid location!")
    else:
        agent = VacuumCleanerAgent(room_a, room_b, start)
        agent.run()
