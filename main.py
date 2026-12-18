# AI Cabin Price Predictor - Linear Regression
sizes = [32, 45, 60, 75, 90]
prices = [15000, 22000, 30000, 38000, 45000]

n = len(sizes)
mean_x = sum(sizes) / n
mean_y = sum(prices) / n

top = sum((x - mean_x) * (y - mean_y) for x, y in zip(sizes, prices))
bottom = sum((x - mean_x) ** 2 for x in sizes)

slope = top / bottom
intercept = mean_y - slope * mean_x

print("AI Model Train ho gaya!")
print(f"Formula: Price = {slope:.2f} * Size + {intercept:.2f}")

size = float(input("Apne cabin ka size m2 mein likhein: "))
predicted_price = slope * size + intercept
print(f"Tumhare {size}m2 cabin ki andazan price hai: {predicted_price:.0f} euros")
