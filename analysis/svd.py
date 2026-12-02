"""Centered SVD metrics for row-normalized image or text embeddings."""

import numpy as np

from eval.p5_common import unit_rows


def _decompose(x, center):
    matrix = unit_rows(x, dtype=np.float64)
    if center:
        matrix -= matrix[0].copy()
        matrix -= matrix.mean(axis=0)
    _, singular, vectors = np.linalg.svd(matrix, full_matrices=False)
    return singular, vectors


def _energy(singular):
    singular = np.asarray(singular, dtype=np.float64)
    if singular.ndim != 1 or np.any(singular < 0) or not np.isfinite(singular).all():
        raise ValueError("Expected a vector of finite, nonnegative singular values")
    scale = singular.max(initial=0)
    if scale == 0:
        return np.zeros_like(singular)
    weights = (singular / scale) ** 2
    return weights / weights.sum()


def _spectrum(singular):
    energy = _energy(singular)
    cumulative = np.minimum(np.cumsum(energy), 1.0)
    if len(cumulative) and energy.any():
        cumulative[-1] = 1.0
    return singular, energy, cumulative


def svd_energy(X, center=True):
    """Return singular values, per-component energy, and cumulative energy."""
    singular, _ = _decompose(X, center)
    return _spectrum(singular)


def topk_energy(cum, ks=(1, 5, 10, 20, 50)):
    """Return {k: energy}; k beyond the spectrum includes all components."""
    if any(k < 1 for k in ks):
        raise ValueError("Energy cutoffs must be positive")
    return {k: float(cum[min(k, len(cum)) - 1]) if len(cum) else 0.0 for k in ks}


def dims_for_energy(cum, thr=(0.9, 0.95)):
    """Return {threshold: minimum dimensions}, or None if unattainable."""
    if any(not 0 < target <= 1 for target in thr):
        raise ValueError("Energy thresholds must be in (0, 1]")
    return {
        target: int(np.searchsorted(cum, target)) + 1
        if len(cum) and cum[-1] >= target else None
        for target in thr
    }


def effective_rank(s):
    """Exponential entropy of squared-singular-value shares."""
    energy = _energy(s)
    positive = energy[energy > 0]
    return float(np.exp(-np.dot(positive, np.log(positive)))) if positive.size else 0.0


def _rank(singular, shape):
    return np.count_nonzero(singular > singular[0] * max(shape) * np.finfo(float).eps)


def _angles(left, right, k):
    cosines = np.linalg.svd(left[:k] @ right[:k].T, compute_uv=False)
    return np.degrees(np.arccos(np.clip(cosines, 0, 1)))


def principal_angles(A, B, k=10):
    """Return the top-k principal angles in degrees, ordered small to large."""
    if not isinstance(k, (int, np.integer)) or k < 1:
        raise ValueError("k must be a positive integer")
    sa, va = _decompose(A, True)
    sb, vb = _decompose(B, True)
    if va.shape[1] != vb.shape[1]:
        raise ValueError("Both modalities must use the same embedding dimension")
    if min(_rank(sa, np.shape(A)), _rank(sb, np.shape(B))) < k:
        raise ValueError("k exceeds the numerical rank of at least one modality")
    return _angles(va, vb, k)
