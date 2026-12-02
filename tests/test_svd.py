import numpy as np
import pandas as pd
import pytest

from analysis.run_svd import run
from analysis.svd import dims_for_energy, effective_rank, principal_angles, svd_energy, topk_energy
from eval.p5_common import FeatureKey


def test_centered_svd_has_known_energy():
    x = [[1, 0, 0], [-1, 0, 0], [1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0]]
    singular, energy, cumulative = svd_energy(x)
    np.testing.assert_allclose(singular, [2, np.sqrt(2), 0])
    np.testing.assert_allclose(energy, [2 / 3, 1 / 3, 0])
    np.testing.assert_allclose(cumulative, [2 / 3, 1, 1])
    assert topk_energy(cumulative, (1, 2, 20)) == pytest.approx({1: 2 / 3, 2: 1, 20: 1})
    assert dims_for_energy(cumulative, (0.6, 0.9)) == {0.6: 1, 0.9: 2}
    assert effective_rank([3, 3, 0]) == pytest.approx(2)


def test_normalization_and_degenerate_energy():
    _, energy, cumulative = svd_energy([[10, 0], [0, 2]], center=False)
    np.testing.assert_allclose(energy, [0.5, 0.5])
    np.testing.assert_allclose(cumulative, [0.5, 1])
    s, _, cumulative = svd_energy(np.tile([1.0, 2.0], (400, 1)))
    np.testing.assert_array_equal(s, [0, 0])
    assert dims_for_energy(cumulative) == {0.9: None, 0.95: None}
    assert effective_rank(s) == 0
    with pytest.raises(ValueError, match="zero vectors"):
        svd_energy([[0, 0]])


def test_principal_angles_known_planes():
    axes = np.eye(3)
    a = np.concatenate((axes[:2], -axes[:2]))
    b = np.concatenate((axes[1:], -axes[1:]))
    np.testing.assert_allclose(principal_angles(a, a, 2), [0, 0], atol=2e-6)
    np.testing.assert_allclose(principal_angles(a, b, 2), [0, 90], atol=2e-6)
    with pytest.raises(ValueError, match="rank"):
        principal_angles(a, b, 3)


def test_runner_reuses_clean_text_and_preserves_condition(tmp_path):
    rng = np.random.default_rng(42)
    root = tmp_path / "features"
    out = tmp_path / "results"
    key = FeatureKey("clip", "pretrained", "flickr", "val", "clean")
    path = root / key.relative_path
    path.parent.mkdir(parents=True)
    images = rng.normal(size=(12, 512)).astype("float32")
    ids = np.asarray([str(i) for i in range(len(images))])
    texts = rng.normal(size=(60, 512)).astype("float32")
    np.savez(path, img_raw=images, img_ids=ids, txt_raw=texts, txt2img=np.repeat(np.arange(12, dtype=np.int64), 5))
    np.savez(root / key.with_(cond="noise").relative_path, img_raw=images, img_ids=ids)
    status = run(root, out, model="clip")
    assert status["available_files"] == 2 and not status["complete"]
    rows = pd.read_csv(out / "svd_energy.csv")
    assert set(zip(rows["cond"], rows["modality"])) == {
        ("clean", "image"), ("clean", "text"), ("noise", "image")}
    angles = pd.read_csv(out / "subspace_angles.csv")
    assert angles.groupby("cond").size().to_dict() == {"clean": 10, "noise": 10}
    np.testing.assert_allclose(angles.query("cond == 'clean'").angle_degrees,
                               angles.query("cond == 'noise'").angle_degrees)
    with pytest.raises(ValueError, match="Missing"):
        run(root, out, model="clip", require_complete=True)
