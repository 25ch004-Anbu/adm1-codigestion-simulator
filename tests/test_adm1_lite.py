import numpy as np

from adm1_lite.adm1 import simulate_adm1_lite


def test_olr_shock_increases_vfa():
    t = np.linspace(0, 60, 150)
    assert simulate_adm1_lite(t, 55.0, 10.0)["VFA"][-1] > simulate_adm1_lite(t, 20.0, 20.0)["VFA"][-1]
