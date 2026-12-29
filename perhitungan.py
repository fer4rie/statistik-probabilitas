import statistics

pins = [
    "Konten 1",
    "Konten 2",
    "Konten 3",
    "Konten 4",
    "Konten 5",
    "Konten 6"
]
impressions = [30990, 14900, 3900, 4310, 5130, 7760]
clicks      = [1070,  319,   102,  123,  141,  123]
saves       = [416,   18,    29,   10,   34,   20]

print("=== ENGAGEMENT RATE & P(SAVE | CLICK) PER PIN ===")
for p, i, c, s in zip(pins, impressions, clicks, saves):
    er = (c + s) / i * 100
    psc = s / c * 100
    print(f"{p:10s} | ER: {er:5.2f}% | P(Save|Click): {psc:5.2f}%")

print("\n=== STATISTIKA DESKRIPTIF ===")
for nama, data in [("Impressions", impressions), ("Pin Clicks", clicks), ("Saves", saves)]:
    print(f"{nama:12s} | Mean: {statistics.mean(data):9.2f} | Median: {statistics.median(data):8.2f} | Std Dev: {statistics.stdev(data):8.2f}")

total_imp = sum(impressions)
total_click = sum(clicks)
total_save = sum(saves)
total_aktivitas = total_click + total_save

print("\n=== PERSENTASE & PROBABILITAS GABUNGAN ===")
print(f"Total Impressions     : {total_imp}")
print(f"Total Pin Clicks      : {total_click} ({total_click / total_aktivitas * 100:.2f}% dari aktivitas)")
print(f"Total Saves           : {total_save} ({total_save / total_aktivitas * 100:.2f}% dari aktivitas)")
print(f"Engagement Rate Total : {total_aktivitas / total_imp * 100:.2f}%")

p_click = total_click / total_imp
p_save_dan_click = total_save / total_imp
p_save_jika_click = p_save_dan_click / p_click
print(f"P(Click)              : {p_click:.4f} ({p_click * 100:.2f}%)")
print(f"P(Save ∩ Click)       : {p_save_dan_click:.4f} ({p_save_dan_click * 100:.2f}%)")
print(f"P(Save | Click)       : {p_save_jika_click:.4f} ({p_save_jika_click * 100:.2f}%)")
