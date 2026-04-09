"""LP: minimise Z = 3x1 + 4x2 subject to slide constraints (OR-Tools GLOP)."""

from ortools.linear_solver import pywraplp


def main() -> None:
    solver = pywraplp.Solver.CreateSolver("GLOP")
    if not solver:
        raise RuntimeError("GLOP solver not available")

    inf = solver.infinity()
    x1 = solver.NumVar(0.0, inf, "x1")
    x2 = solver.NumVar(0.0, inf, "x2")

    solver.Add(x1 + 3 * x2 >= 10)
    solver.Add(2 * x1 + x2 >= 6)

    solver.Minimize(3 * x1 + 4 * x2)

    status = solver.Solve()
    if status != pywraplp.Solver.OPTIMAL:
        raise RuntimeError(f"No optimal solution (status={status})")

    z = solver.Objective().Value()
    v1 = x1.solution_value()
    v2 = x2.solution_value()
    print(f"Optimal Z = {z:.6g}")
    print(f"x1 = {v1:.6g}, x2 = {v2:.6g}")


if __name__ == "__main__":
    main()
