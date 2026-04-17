

GAME_STATE = {
    "current_room": "cell_01",
    "previous_room": None,

    "visited_rooms": set(),
    "revealed_secret_exits": set(),

    "attributes": {
        "habilidade": None,
        "energia": None,
        "energia_max": None,
        "sorte": None,
        "sorte_max": None,
    },

    "inventory": {
        "keys": set(),
        "weapons": [],
        "armor": None,
        "items": [],
        "gold": 0,
    },

    "flags": set(),


    "triggered_traps": set(),
    "solved_puzzles": set(),


    "current_enemy": None,
    "in_combat": False,

    "game_over": False,
}