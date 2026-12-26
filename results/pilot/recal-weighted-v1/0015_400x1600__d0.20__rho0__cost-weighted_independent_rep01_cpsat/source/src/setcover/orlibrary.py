"""Importador e validador de instâncias Set Cover no formato padrão da OR-Library (Beasley)."""

from pathlib import Path
import statistics

from .generator import describe, fingerprint
from .solution import check_problem


def parse_orlibrary_text(text, *, name="orlibrary-instance"):
    """Converte texto no formato Beasley (m n, n custos, m linhas com contagem + índices 1-based)."""
    tokens = text.split()
    if len(tokens) < 2:
        raise ValueError("Arquivo OR-Library vazio ou sem cabeçalho m n")
    try:
        ints = [int(tok) for tok in tokens]
    except ValueError as exc:
        raise ValueError("Formato OR-Library exige apenas inteiros") from exc

    m, n = ints[0], ints[1]
    if m < 1 or n < 1:
        raise ValueError("Dimensões m e n devem ser positivas")
    if len(ints) < 2 + n:
        raise ValueError("Custos insuficientes para n colunas")

    costs = ints[2 : 2 + n]
    pos = 2 + n
    matrix = [[0] * n for _ in range(m)]

    for i in range(m):
        if pos >= len(ints):
            raise ValueError(f"Linha {i + 1} ausente no arquivo OR-Library")
        count = ints[pos]
        pos += 1
        if count < 1 or pos + count > len(ints):
            raise ValueError(f"Contagem inválida na linha {i + 1}: {count}")
        for col_1based in ints[pos : pos + count]:
            if not 1 <= col_1based <= n:
                raise ValueError(f"Índice de coluna fora do intervalo [1, {n}]: {col_1based}")
            matrix[i][col_1based - 1] = 1
        pos += count

    if pos != len(ints):
        raise ValueError(f"Tokens extras após as {m} linhas: {len(ints) - pos}")

    check_problem(matrix, costs)
    desc = describe(matrix, costs)
    desc["row_degree_summary"] = {
        "min": min(desc["row_degrees"]),
        "mean": statistics.mean(desc["row_degrees"]),
        "population_sd": statistics.pstdev(desc["row_degrees"]),
        "max": max(desc["row_degrees"]),
    }

    record = {
        "schema_version": 2,
        "source": "orlibrary",
        "name": name,
        "m": m,
        "n": n,
        "matrix": matrix,
        "costs": costs,
        "descriptors": desc,
    }
    record["sha256"] = fingerprint(record)
    return record


def load_orlibrary_file(path):
    p = Path(path)
    return parse_orlibrary_text(p.read_text(encoding="utf-8"), name=p.stem)
