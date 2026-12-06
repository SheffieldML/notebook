"""Aperiodic Matérn kernels as the RKHS complement of PeriodicMatern*.

Implements k_a = k - k_p for Matérn 3/2 and 5/2, following Durrande et al.
(2016), PeerJ Computer Science 2:e50, https://doi.org/10.7717/peerj-cs.50

Prefer ``GPy.kern.AperiodicMatern32`` / ``AperiodicMatern52`` when those are
upstreamed (CIP-000B Phase 3). Until then, import from this module.
"""

from __future__ import annotations

import numpy as np

import GPy


class AperiodicMatern32(GPy.kern.Kern):
    """Aperiodic subspace (up to a given frequency) of a Matérn 3/2 RKHS.

    Only defined for ``input_dim=1``.
    """

    def __init__(
        self,
        input_dim=1,
        variance=1.0,
        lengthscale=1.0,
        period=2.0 * np.pi,
        n_freq=10,
        lower=0.0,
        upper=4 * np.pi,
        active_dims=None,
        name="aperiodic_Matern32",
    ):
        self.per_kern = GPy.kern.PeriodicMatern32(
            input_dim,
            variance,
            lengthscale,
            period,
            n_freq,
            lower,
            upper,
            active_dims,
            name="dummy kernel",
        )
        self.whole_kern = GPy.kern.Matern32(
            input_dim, variance, lengthscale, name="dummy kernel"
        )
        GPy.kern.Kern.__init__(self, input_dim, active_dims, name)

        self.variance = GPy.core.Param(
            "variance",
            np.float64(variance),
            GPy.core.parameterization.transformations.Logexp(),
        )
        self.lengthscale = GPy.core.Param(
            "lengthscale",
            np.float64(lengthscale),
            GPy.core.parameterization.transformations.Logexp(),
        )
        self.period = GPy.core.Param(
            "period",
            np.float64(period),
            GPy.core.parameterization.transformations.Logexp(),
        )
        self.link_parameters(self.variance, self.lengthscale, self.period)

    def parameters_changed(self):
        self.whole_kern.variance = self.variance * 1.0
        self.per_kern.variance = self.variance * 1.0
        self.whole_kern.lengthscale = self.lengthscale * 1.0
        self.per_kern.lengthscale = self.lengthscale * 1.0
        self.per_kern.period = self.period * 1.0

    def K(self, X, X2=None):
        return self.whole_kern.K(X, X2) - self.per_kern.K(X, X2)

    def Kdiag(self, X):
        return np.diag(self.K(X))

    def update_gradients_full(self, dL_dK, X, X2=None):
        self.whole_kern.update_gradients_full(dL_dK, X, X2)
        self.per_kern.update_gradients_full(-dL_dK, X, X2)
        self.variance.gradient = (
            self.whole_kern.variance.gradient + self.per_kern.variance.gradient
        )
        self.lengthscale.gradient = (
            self.whole_kern.lengthscale.gradient
            + self.per_kern.lengthscale.gradient
        )
        self.period.gradient = self.per_kern.period.gradient


class AperiodicMatern52(GPy.kern.Kern):
    """Aperiodic subspace (up to a given frequency) of a Matérn 5/2 RKHS.

    Only defined for ``input_dim=1``.
    """

    def __init__(
        self,
        input_dim=1,
        variance=1.0,
        lengthscale=1.0,
        period=2.0 * np.pi,
        n_freq=10,
        lower=0.0,
        upper=4 * np.pi,
        active_dims=None,
        name="aperiodic_Matern52",
    ):
        self.per_kern = GPy.kern.PeriodicMatern52(
            input_dim,
            variance,
            lengthscale,
            period,
            n_freq,
            lower,
            upper,
            active_dims,
            name="dummy kernel",
        )
        self.whole_kern = GPy.kern.Matern52(
            input_dim, variance, lengthscale, name="dummy kernel"
        )
        GPy.kern.Kern.__init__(self, input_dim, active_dims, name)

        self.variance = GPy.core.Param(
            "variance",
            np.float64(variance),
            GPy.core.parameterization.transformations.Logexp(),
        )
        self.lengthscale = GPy.core.Param(
            "lengthscale",
            np.float64(lengthscale),
            GPy.core.parameterization.transformations.Logexp(),
        )
        self.period = GPy.core.Param(
            "period",
            np.float64(period),
            GPy.core.parameterization.transformations.Logexp(),
        )
        self.link_parameters(self.variance, self.lengthscale, self.period)

    def parameters_changed(self):
        self.whole_kern.variance = self.variance * 1.0
        self.per_kern.variance = self.variance * 1.0
        self.whole_kern.lengthscale = self.lengthscale * 1.0
        self.per_kern.lengthscale = self.lengthscale * 1.0
        self.per_kern.period = self.period * 1.0

    def K(self, X, X2=None):
        return self.whole_kern.K(X, X2) - self.per_kern.K(X, X2)

    def Kdiag(self, X):
        return np.diag(self.K(X))

    def update_gradients_full(self, dL_dK, X, X2=None):
        self.whole_kern.update_gradients_full(dL_dK, X, X2)
        self.per_kern.update_gradients_full(-dL_dK, X, X2)
        self.variance.gradient = (
            self.whole_kern.variance.gradient + self.per_kern.variance.gradient
        )
        self.lengthscale.gradient = (
            self.whole_kern.lengthscale.gradient
            + self.per_kern.lengthscale.gradient
        )
        self.period.gradient = self.per_kern.period.gradient


def load_aperiodic_classes():
    """Return ``(AperiodicMatern32, AperiodicMatern52)``, preferring GPy.kern."""
    try:
        from GPy.kern import AperiodicMatern32 as K32
        from GPy.kern import AperiodicMatern52 as K52

        return K32, K52
    except ImportError:
        return AperiodicMatern32, AperiodicMatern52
