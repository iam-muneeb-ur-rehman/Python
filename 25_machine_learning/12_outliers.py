"""Find unusual values with z-scores and with the IQR rule."""

from statistics import mean, quantiles, stdev

readings = [21, 22, 20, 23, 21, 22, 48, 20, 21, 22]

average, spread = mean(readings), stdev(readings)
print("z-score:", [x for x in readings if abs(x - average) / spread > 2.5])

q1, _, q3 = quantiles(readings, n=4)
margin = 1.5 * (q3 - q1)
print("IQR:    ", [x for x in readings if not q1 - margin <= x <= q3 + margin])
