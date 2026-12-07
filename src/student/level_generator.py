"""Assemble a level, checking the original request before returning it."""
from collections import Counter
from heapq import heappop, heappush
from random import Random

from src.api import (GenerationFailure, LevelDefinition, LevelSpecification,
                     TerrainGeneratorContract, TerrainTopology,
                     to_artifact_definition, to_character_definition, to_enemy_definition)
from src.student.artifact import Artifact
from src.student.character import Character
from src.student.enemy import Enemy
from src.student.geometry import alternate_path, distances, floor_graph


def _pick_endpoints(graph, spec, random):
    topology = spec.terrain_spec.topology
    max_moves = min(spec.max_route_moves, spec.max_turns - 1)
    if topology is TerrainTopology.BRANCHING_TREE:
        # Prefer leaves for the branching examples, but allow other pairs when needed.
        leaf_preferences = (True, False)
    else:
        leaf_preferences = (topology in (TerrainTopology.STRAIGHT_PATH, TerrainTopology.BENT_PATH),)

    for leaves_only in leaf_preferences:
        endpoints = [p for p, edges in graph.items() if not leaves_only or len(edges) == 1]
        random.shuffle(endpoints)
        for start in endpoints:
            lengths = distances(graph, start)
            for end in endpoints:
                if start == end:
                    continue
                moves = lengths[end]
                if not spec.min_route_moves <= moves <= max_moves:
                    continue
                if spec.require_alternate_path and not alternate_path(graph, start, end):
                    continue
                return start, end
    return None


def _fits_turn_limit(graph, start, end, enemies, max_turns):
    # Each enemy on a route tile takes one adjacent ENGAGE before moving onto it.
    # A minimum-turn route can be simple, so each tile is charged at most once.
    enemy_counts = Counter(enemy.position for enemy in enemies)
    best = {start: 0}
    pending = [(0, start)]
    while pending:
        turns, position = heappop(pending)
        if turns != best[position]:
            continue
        if position == end:
            return True
        for other in graph[position]:
            arrival = turns + 1 + enemy_counts[other]
            # Leave one turn to issue EXIT after arriving.
            if arrival < best.get(other, max_turns):
                best[other] = arrival
                heappush(pending, (arrival, other))
    return False


class LevelGenerator:
    """Use the supplied TerrainGeneratorContract; do not instantiate a replacement."""

    def __init__(self, terrain_generator: TerrainGeneratorContract) -> None:
        self._terrain_generator = terrain_generator

    def generate_level(self, specification: LevelSpecification, seed: int) -> LevelDefinition:
        if type(specification) is not LevelSpecification:
            raise TypeError("Expected LevelSpecification")
        if type(seed) is not int or seed < 0:
            raise ValueError("Seed must be a nonnegative integer")
        spec = specification
        random = Random(seed)
        for attempt in range(spec.max_attempts):
            try:
                terrain = self._terrain_generator.generate_terrain(spec.terrain_spec, seed + attempt)
            except GenerationFailure:
                continue
            graph = floor_graph(terrain)
            if len(graph) < 2:
                continue
            if len(distances(graph, next(iter(graph)))) != len(graph):
                continue
            if sum(len(edges) >= 3 for edges in graph.values()) < spec.min_branch_tiles:
                continue
            if sum(len(edges) == 1 for edges in graph.values()) > spec.max_dead_end_tiles:
                continue
            pair = _pick_endpoints(graph, spec, random)
            if pair is None:
                continue
            start, end = pair
            available = [p for p in graph if spec.allow_entities_on_endpoints or p not in pair]
            # Enemies cannot start on the explorer even when endpoint placement
            # is allowed. Place them first so artifacts cannot use their slots.
            enemy_slots = [p for p in available if p != start]
            total = spec.artifact_count + spec.enemy_count
            if ((spec.enemy_count and not enemy_slots) or (total and not available)
                    or (not spec.allow_entity_overlap and total > len(available))):
                continue
            random.shuffle(enemy_slots)
            enemies = []
            for index in range(spec.enemy_count):
                if not enemy_slots:
                    break
                position = random.choice(enemy_slots) if spec.allow_entity_overlap else enemy_slots.pop()
                penalty = random.randint(spec.enemy_penalty_min, spec.enemy_penalty_max)
                enemies.append(to_enemy_definition(Enemy(f"enemy-{index}", position, penalty)))
                if not spec.allow_entity_overlap:
                    available.remove(position)
            if len(enemies) != spec.enemy_count:
                continue
            artifacts = []
            for index in range(spec.artifact_count):
                position = random.choice(available)
                if not spec.allow_entity_overlap:
                    available.remove(position)
                value = random.randint(spec.artifact_value_min, spec.artifact_value_max)
                artifacts.append(to_artifact_definition(Artifact(f"artifact-{index}", position, value)))
            if enemies and not _fits_turn_limit(graph, start, end, enemies, spec.max_turns):
                continue
            return LevelDefinition(level_id=spec.level_id, profile_id=spec.profile_id, seed=seed,
                terrain=terrain, start=start, exit=end,
                character=to_character_definition(Character(spec.agent_id)),
                artifacts=tuple(artifacts), enemies=tuple(enemies))
        raise GenerationFailure("LevelGenerator", "No level found within the attempt budget")
