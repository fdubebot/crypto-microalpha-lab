from __future__ import annotations


def target_position(prob_up: float, max_abs_position: float = 1.0) -> float:
    edge = (prob_up - 0.5) * 2.0
    if edge > max_abs_position:
        return max_abs_position
    if edge < -max_abs_position:
        return -max_abs_position
    return edge
