"""Família v0.3: rejeição de suportes uniformes, sem reparo ou seleção por solve."""

import math
import random
import statistics
from collections import Counter
from time import perf_counter

from .generator import describe, fingerprint

VERSION = "0.3.0"
KEYS = {"m", "n", "k", "rho", "seed"}


def check_config(config):
    if not isinstance(config, dict) or set(config) != KEYS:
        raise ValueError(f"Campos exigidos: {sorted(KEYS)}")
    for key in KEYS - {"rho"}:
        if type(config[key]) is not int:
            raise ValueError(f"{key} deve ser inteiro")
    m, n, k = (config[key] for key in ("m", "n", "k"))
    rho = config["rho"]
    if type(rho) not in (int, float) or rho not in (0, 0.5):
        raise ValueError("rho deve ser 0 ou 0.5")
    if m < 1 or n < 1 or not 1 <= k <= m:
        raise ValueError("Dimensões/cardinalidade inviáveis")
    if rho == 0.5 and n % 2:
        raise ValueError("Duplicação em pares exige n par")
    q = n if rho == 0 else n // 2
    if q > math.comb(m, k) or q * k < m:
        raise ValueError("Número de suportes ou cobertura matematicamente inviável")
    return q


def descriptors(matrix, costs):
    result = describe(matrix, costs)
    columns = list(zip(*matrix))
    unique = sorted(set(columns))
    unique_matrix = [list(row) for row in zip(*unique)]
    result.update({
        "q": len(unique), "multiplicities": sorted(Counter(columns).values()),
        "unique_mean_pairwise_jaccard": describe(unique_matrix, [1] * len(unique))["mean_pairwise_jaccard"],
        "duplicate_row_excess": len(matrix) - len(set(map(tuple, matrix))),
        "row_degree_summary": {"min": min(result["row_degrees"]),
                               "mean": statistics.mean(result["row_degrees"]),
                               "population_sd": statistics.pstdev(result["row_degrees"]),
                               "max": max(result["row_degrees"])},
    })
    return result


def generate(config, *, timings=None):
    start = perf_counter()
    record = {"schema_version": 2, "generator_version": VERSION,
              "config": dict(config), "rng": "random.Random/MT19937",
              "limits": {"attempts": 100, "draws_per_q": 100}, "attempts": []}
    try:
        q = check_config(config)
    except ValueError as exc:
        record.update(status="generation_failed", reason=str(exc))
        record["sha256"] = fingerprint(record)
        return record
    m, n, k = (config[key] for key in ("m", "n", "k"))
    rng = random.Random(config["seed"])
    for attempt in range(1, 101):
        supports, seen, rejected = [], set(), []
        for draw in range(1, 100 * q + 1):
            support = tuple(sorted(rng.sample(range(m), k)))
            if support in seen:
                rejected.append({"draw": draw, "reason": "duplicate_support", "support": list(support)})
            else:
                supports.append(support)
                seen.add(support)
            if len(supports) == q:
                break
        missing = sorted(set(range(m)) - set().union(*map(set, supports)))
        reason = "draw_limit" if len(supports) < q else "uncovered_rows" if missing else None
        record["attempts"].append({"attempt": attempt, "draws": draw,
                                   "rejections": rejected, "missing_rows": missing,
                                   "reason": reason, "accepted": reason is None})
        if reason is None:
            classes = [i for i in range(q) for _ in range(n // q)]
            rng.shuffle(classes)
            matrix = [[int(i in seen_support) for seen_support in (supports[c] for c in classes)]
                      for i in range(m)]
            record.update(status="generated", matrix=matrix, costs=[1] * n,
                          supports=[list(s) for s in supports], classes=classes,
                          representative_cover=[classes.index(c) for c in range(q)])
            desc_start = perf_counter()
            record["descriptors"] = descriptors(matrix, record["costs"])
            if timings is not None:
                timings.update(generation_s=desc_start-start, descriptors_s=perf_counter()-desc_start)
            break
    else:
        record.update(status="generation_failed", reason="attempt_limit")
    record["sha256"] = fingerprint(record)
    if record["status"] == "generated":
        validate(record)
    return record


def validate(record):
    if record.get("schema_version") != 2 or record.get("generator_version") != VERSION:
        raise ValueError("Esquema/gerador incompatível")
    q = check_config(record["config"])
    m, n, k = (record["config"][key] for key in ("m", "n", "k"))
    matrix, costs = record["matrix"], record["costs"]
    if len(matrix) != m or any(len(row) != n or any(type(v) is not int or v not in (0, 1) for v in row) for row in matrix):
        raise ValueError("Matriz inválida")
    if len(costs) != n or any(type(c) is not int or c != 1 for c in costs):
        raise ValueError("Custos devem ser unitários")
    columns = [tuple(i for i in range(m) if matrix[i][j]) for j in range(n)]
    counts = Counter(columns)
    if any(len(s) != k for s in columns) or len(counts) != q or set(counts.values()) != {n // q}:
        raise ValueError("Cardinalidade, diversidade ou multiplicidades inválidas")
    if not all(map(any, matrix)) or sum(map(sum, matrix)) != n*k:
        raise ValueError("Cobertura/incidências inválidas")
    supports = record["supports"]
    if len(supports) != q or len(set(map(tuple, supports))) != q:
        raise ValueError("Suportes distintos inválidos")
    classes = record["classes"]
    if len(classes) != n or any(type(c) is not int or not 0 <= c < q for c in classes):
        raise ValueError("Mapa de classes inválido")
    if any(list(columns[j]) != supports[c] for j, c in enumerate(classes)):
        raise ValueError("Mapa não corresponde à matriz")
    cover = record["representative_cover"]
    if cover != [classes.index(c) for c in range(q)]:
        raise ValueError("Certificado de representantes inválido")
    if record["descriptors"] != descriptors(matrix, costs):
        raise ValueError("Descritores inconsistentes")
    if record["sha256"] != fingerprint(record):
        raise ValueError("SHA-256 inconsistente")


def derive_seed(master, phase, size, cell, replicate):
    """Codificação JSON evita colisões por delimitadores; primeiros 64 bits, big endian."""
    import hashlib
    import json
    payload = json.dumps([master, phase, size, cell, replicate], ensure_ascii=False, separators=(",", ":"))
    return int.from_bytes(hashlib.sha256(payload.encode("utf-8")).digest()[:8], "big")
