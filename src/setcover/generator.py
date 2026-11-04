"""Protótipo factível; não garante ótimo nem controle fatorial independente."""

import hashlib
import json
import math
import random
from collections import Counter
from itertools import combinations

GENERATOR_VERSION = "0.1.0"
CONFIG_KEYS = {"m", "n", "density", "seed", "cost_min", "cost_max"}


def check_config(config):
    if not isinstance(config, dict) or set(config) != CONFIG_KEYS:
        raise ValueError(f"Configuração deve conter exatamente: {sorted(CONFIG_KEYS)}")
    for key in CONFIG_KEYS - {"density"}:
        if type(config[key]) is not int:
            raise ValueError(f"{key} deve ser inteiro")
    m, n = config["m"], config["n"]
    if m < 1 or n < 1:
        raise ValueError("m e n devem ser positivos")
    d = config["density"]
    if type(d) not in (float, int) or not math.isfinite(d) or not 1 / n <= d <= 1:
        raise ValueError("density deve estar entre 1/n e 1")
    if not 1 <= config["cost_min"] <= config["cost_max"]:
        raise ValueError("Custos devem satisfazer 1 <= cost_min <= cost_max")


def target_nonzeros(config):
    m, n = config["m"], config["n"]
    return max(m, min(m * n, math.floor(config["density"] * m * n + 0.5)))


def describe(matrix, costs):
    """Descritores exatos para matrizes pequenas, já validadas."""
    m, n = len(matrix), len(costs)
    columns = [tuple(row[j] for row in matrix) for j in range(n)]
    supports = [{i for i, value in enumerate(col) if value} for col in columns]
    pair_count, jaccard_sum = 0, 0.0
    for a, b in combinations(supports, 2):
        union = a | b
        if union:
            pair_count += 1
            jaccard_sum += len(a & b) / len(union)
    row_degrees = [sum(row) for row in matrix]
    column_degrees = [sum(col) for col in columns]
    return {
        "m": m, "n": n, "nonzeros": sum(row_degrees),
        "density": sum(row_degrees) / (m * n),
        "row_degrees": row_degrees, "column_degrees": column_degrees,
        "empty_columns": column_degrees.count(0),
        "mean_pairwise_jaccard": jaccard_sum / pair_count if pair_count else None,
        "jaccard_pairs": pair_count,
        "duplicate_column_excess": n - len(Counter(columns)),
        "equal_cost_duplicate_excess": n - len(Counter(zip(columns, costs))),
        "cost_min": min(costs), "cost_max": max(costs),
        "cost_mean": sum(costs) / n,
    }


def fingerprint(record):
    payload = {key: value for key, value in record.items() if key != "sha256"}
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"),
                           ensure_ascii=False, allow_nan=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def generate(config):
    check_config(config)
    m, n = config["m"], config["n"]
    rng = random.Random(config["seed"])
    matrix = [[0] * n for _ in range(m)]
    cover = set()
    for row in matrix:
        j = rng.randrange(n)
        row[j] = 1
        cover.add(j)
    empty = [i * n + j for i in range(m) for j in range(n) if matrix[i][j] == 0]
    for position in rng.sample(empty, target_nonzeros(config) - m):
        i, j = divmod(position, n)
        matrix[i][j] = 1
    costs = [rng.randint(config["cost_min"], config["cost_max"]) for _ in range(n)]
    record = {
        "schema_version": 1, "generator_version": GENERATOR_VERSION,
        "config": dict(config), "matrix": matrix, "costs": costs,
        "planted_cover": sorted(cover), "descriptors": describe(matrix, costs),
    }
    record["sha256"] = fingerprint(record)
    validate(record)
    return record


def validate(record):
    """Rejeita corrupção e inconsistências sem confiar no hash ou descritores."""
    expected = {"schema_version", "generator_version", "config", "matrix", "costs",
                "planted_cover", "descriptors", "sha256"}
    if not isinstance(record, dict) or set(record) != expected:
        raise ValueError("Campos de instância incompatíveis")
    if type(record["schema_version"]) is not int or record["schema_version"] != 1:
        raise ValueError("Versão de esquema incompatível")
    if record["generator_version"] != GENERATOR_VERSION:
        raise ValueError("Versão do gerador incompatível")
    check_config(record["config"])
    config = record["config"]
    m, n = config["m"], config["n"]
    matrix, costs, cover = record["matrix"], record["costs"], record["planted_cover"]
    if not isinstance(matrix, list) or len(matrix) != m:
        raise ValueError("Número incorreto de linhas")
    if any(not isinstance(row, list) or len(row) != n or
           any(type(value) is not int or value not in (0, 1) for value in row)
           for row in matrix):
        raise ValueError("Matriz deve ser binária e retangular")
    if not isinstance(costs, list) or len(costs) != n or any(
        type(c) is not int or not config["cost_min"] <= c <= config["cost_max"] for c in costs
    ):
        raise ValueError("Custos inconsistentes")
    if not isinstance(cover, list) or any(type(j) is not int or not 0 <= j < n for j in cover):
        raise ValueError("Índices da cobertura inválidos")
    if len(set(cover)) != len(cover) or any(not any(row[j] for j in cover) for row in matrix):
        raise ValueError("Cobertura plantada inválida")
    if sum(map(sum, matrix)) != target_nonzeros(config):
        raise ValueError("Número de incidências inconsistente com configuração")
    if record["descriptors"] != describe(matrix, costs):
        raise ValueError("Descritores inconsistentes")
    if record["sha256"] != fingerprint(record):
        raise ValueError("SHA-256 inconsistente")
