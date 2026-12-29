"""Recursive FFT, checked against the direct formula."""

import cmath


def fft(x):
    if len(x) == 1:
        return x
    even, odd = fft(x[::2]), fft(x[1::2])
    turned = [cmath.exp(-2j * cmath.pi * k / len(x)) * value for k, value in enumerate(odd)]
    return [e + t for e, t in zip(even, turned)] + [e - t for e, t in zip(even, turned)]


def dft(x):
    return [sum(v * cmath.exp(-2j * cmath.pi * k * n / len(x)) for n, v in enumerate(x))
            for k in range(len(x))]


signal = [0, 1, 2, 3, 4, 3, 2, 1]  # the length must be a power of two
spectrum = fft(signal)
print([round(abs(value), 3) for value in spectrum])
print("Same as the DFT:", all(abs(a - b) < 1e-9 for a, b in zip(spectrum, dft(signal))))
