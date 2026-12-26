"""Verificação inteira independente do solver; enumeração apenas minúscula."""

from fractions import Fraction
import math
from itertools import product

from .generator import fingerprint


def check_problem(matrix, costs):
    if not matrix or not costs or any(len(row) != len(costs) or any(type(a) is not int or a not in (0, 1) for a in row) for row in matrix):
        raise ValueError("Matriz binária retangular não vazia exigida")
    if any(type(c) is not int or c <= 0 for c in costs):
        raise ValueError("Custos inteiros positivos exigidos")


def verify(matrix, costs, values, objective=None, tolerance=1e-6):
    check_problem(matrix, costs)
    if not 0 <= tolerance < 0.5 or len(values) != len(costs):
        raise ValueError("Dimensão/tolerância inválida")
    binary = []
    for value in values:
        if not isinstance(value, (int, float)) or not math.isfinite(value) or min(abs(value), abs(value-1)) > tolerance:
            raise ValueError("Solução fora do domínio binário")
        binary.append(int(value > 0.5))
    if any(sum(a*x for a, x in zip(row, binary)) < 1 for row in matrix):
        raise ValueError("Solução não cobre todas as linhas")
    cost = sum(c*x for c, x in zip(costs, binary))
    if objective is not None and (not math.isfinite(objective) or abs(cost-objective) > tolerance):
        raise ValueError("Objetivo inconsistente")
    cert = {"selected": [j for j, x in enumerate(binary) if x], "values": binary, "cost": cost}
    cert["sha256"] = fingerprint(cert)
    return cert


def greedy(matrix, costs):
    check_problem(matrix, costs)
    supports = [tuple(i for i, row in enumerate(matrix) if row[j]) for j in range(len(costs))]
    uncovered, selected = set(range(len(matrix))), []
    while uncovered:
        j = min(
            range(len(costs)),
            key=lambda j: (-Fraction(len(uncovered.intersection(supports[j])), costs[j]), supports[j], j),
        )
        if not uncovered.intersection(supports[j]):
            raise ValueError("Instância inviável")
        selected.append(j)
        uncovered.difference_update(supports[j])
    cert = verify(matrix, costs, [int(j in selected) for j in range(len(costs))])
    version = "unit-greedy-lex-1" if all(c == 1 for c in costs) else "chvatal-greedy-lex-2"
    result = {"version": version, "selection_order": selected, "certificate": cert}
    result["sha256"] = fingerprint(result)
    return result


def exhaustive(matrix, costs):
    check_problem(matrix, costs)
    if len(costs) > 20:
        raise ValueError("Enumeração limitada a 20 variáveis")
    best, count = None, 0
    for values in product((0, 1), repeat=len(costs)):
        if all(sum(a*x for a, x in zip(row, values)) >= 1 for row in matrix):
            cost = sum(c*x for c, x in zip(costs, values))
            if best is None or cost < best:
                best, count = cost, 1
            elif cost == best:
                count += 1
    return {"objective": best, "optimal_solutions": count}
