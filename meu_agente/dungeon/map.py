DUNGEON = {
    "cell_01": {
        "name": "Cela Abandonada",
        "desc": "Escuro, frio, pedra úmida e grades enferrujadas.",
        "exits": {
            "N": {"to": "corridor_a", "locked": False}
        },
        "encounter": None,
        "trap": None,
        "loot": [{"type": "item", "id": "rusty_key", "name": "Chave Enferrujada"}],
        "puzzle": None,
        "secret_exits": {}
    },

    "corridor_a": {
        "name": "Corredor Estreito",
        "desc": "Um corredor longo com marcas no chão e um cheiro de mofo.",
        "exits": {
            "S": {"to": "cell_01", "locked": False},
            "E": {"to": "snake_nest", "locked": False},
            "N": {"to": "bridge_room", "locked": False},
        },
        "encounter": None,
        "trap": {"type": "dart_trap", "armed": True, "damage": 2, "test": "SORTE"},
        "loot": [],
        "puzzle": None,
        "secret_exits": {
            "W": {"to": "hidden_cache", "requires": {"type": "check", "kind": "OBSERVACAO_NARRATIVA"}}
        }
    },

    "snake_nest": {
        "name": "Ninho de Cobras",
        "desc": "O chão é quente aqui. Um sibilar ecoa das sombras.",
        "exits": {
            "W": {"to": "corridor_a", "locked": False}
        },
        "encounter": {"type": "cobra_gigante", "skill": 6, "stamina": 5},
        "trap": None,
        "loot": [{"type": "potion", "id": "potion_stamina", "name": "Poção de Energia", "heal": 4}],
        "puzzle": None,
        "secret_exits": {}
    },

    "bridge_room": {
        "name": "Sala da Ponte Instável",
        "desc": "Uma ponte estreita sobre um fosso. Pedras soltas rangem sob o peso.",
        "exits": {
            "S": {"to": "corridor_a", "locked": False},
            "N": {"to": "lever_puzzle", "locked": False, "blocked_by": "bridge_collapsed"}
        },
        "encounter": {"type": "goblins", "count": 2, "skill": 5, "stamina": 4},
        "trap": {"type": "bridge", "armed": True, "test": "SORTE", "on_fail_flag": "bridge_collapsed"},
        "loot": [{"type": "weapon", "id": "club", "name": "Porrete Pesado", "bonus_damage": 1}],
        "puzzle": None,
        "secret_exits": {}
    },

    "lever_puzzle": {
        "name": "Sala das Alavancas",
        "desc": "Três alavancas com símbolos antigos. Um clique ecoa quando tocadas.",
        "exits": {
            "S": {"to": "bridge_room", "locked": False},
            "E": {"to": "boss_gate", "locked": True, "unlocks_with_flag": "lever_sequence_solved"}
        },
        "encounter": None,
        "trap": {"type": "floor_false", "armed": True, "damage": 3, "test": "SORTE"},
        "loot": [{"type": "scroll", "id": "enchant_scroll", "name": "Pergaminho de Encantamento", "weapon_bonus": 1}],
        "puzzle": {
            "type": "lever_sequence",
            "solution": ["A", "C", "B"],   
            "tries": 0,
            "max_tries": 3,
            "success_flag": "lever_sequence_solved"
        },
        "secret_exits": {}
    },

    "boss_gate": {
        "name": "Portão do Fim",
        "desc": "Um portão de ferro. O ar aqui é mais gelado e pesado.",
        "exits": {},
        "encounter": {"type": "orc_guard", "skill": 7, "stamina": 8},
        "trap": None,
        "loot": [{"type": "armor", "id": "leather", "name": "Armadura Reforçada", "max_stamina_bonus": 2}],
        "puzzle": None,
        "secret_exits": {}
    },

    "hidden_cache": {
        "name": "Depósito Oculto",
        "desc": "Uma fenda na parede leva a um espaço apertado com suprimentos antigos.",
        "exits": {"E": {"to": "corridor_a", "locked": False}},
        "encounter": None,
        "trap": None,
        "loot": [{"type": "item", "id": "iron_key", "name": "Chave de Ferro"}],
        "puzzle": None,
        "secret_exits": {}
    }
}

GAME_STATE = {
    "current_room": "cell_01",
    "visited": set(),
    "flags": set(),          
    "inventory": set(),      
}