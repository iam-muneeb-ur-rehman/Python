"""Turn seconds into hours, minutes and seconds."""

total = 98_765
minutes, seconds = divmod(total, 60)
hours, minutes = divmod(minutes, 60)
print(f"{total} s = {hours:02}:{minutes:02}:{seconds:02}")
