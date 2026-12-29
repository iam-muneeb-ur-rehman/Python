"""Estimate a position from noisy measurements with a 1-D Kalman filter."""

import random


def kalman(measurements, noise, movement=0.01):
    estimate, uncertainty = measurements[0], noise
    for measurement in measurements:
        uncertainty += movement
        gain = uncertainty / (uncertainty + noise)
        estimate += gain * (measurement - estimate)
        uncertainty *= 1 - gain
        yield estimate


random.seed(5)
truth = 50
measurements = [random.gauss(truth, 2) for _ in range(40)]
estimates = list(kalman(measurements, noise=4))

sensor_error = sum(abs(m - truth) for m in measurements[20:]) / 20
filter_error = sum(abs(e - truth) for e in estimates[20:]) / 20
print(f"average sensor error: {sensor_error:.2f}")
print(f"average filter error: {filter_error:.2f}")
