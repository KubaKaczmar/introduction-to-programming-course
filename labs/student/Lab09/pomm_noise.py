# Lab 09 · How noisy is POMM?
# Run from the Lab09 folder:  python pomm_noise.py
# Write each step under its comment. Run after every step.

# ---------------------------------------------------------------- In class

# Step 1. Import NumPy and Matplotlib. Read columns 2, 8 and 10 with np.loadtxt.
#         Print the shape and the first three rows.
import matplotlib.pyplot as plt
import numpy as np

data = np.loadtxt("data/POMM.NA.tenv3", skiprows=1, usecols=(2, 8, 10))
#print("shape:",data.shape)
#print(data[:3])

#print("east integer part:", np.unique(np.loadtxt("data/POMM.NA.tenv3", skiprows=1, usecols=(7))))

# Step 2. Make year, east_mm and north_mm from the three columns.
year = data[:, 0]
east_mm = data[:,1]*1000
north_mm = data[:,2]*1000
#print(east_mm)
#print(year)
#print(east_mm)

# Step 3. Keep the days before the earthquake (year < 2004.742).
#         Make t and east. Print how many days, and the first and last year.
before = year <2004.742
#print(before)
#print(before.sum())
t=year[before]
east = east_mm[before]
#print(east)
#print("First Day",t[0])
print("Last Day", t[-1])

# Step 4. Plot east against t. Save results/east_raw.png.
plt.plot(t, east, ".", markersize=2)
plt.xlabel("Year")
plt.ylabel("East Position (mm)")
plt.title("POMM East Pos")
#plt.show()
plt.savefig("results/east_raw.png")
plt.close()

# Step 5. Fit a straight line with np.polyfit. Print slope and intercept.

slope, intercept = np.polyfit(t, east,1)
print("Slope", slope)
print("Intercept", intercept)

# Step 6. Make trend and residual. Plot the residual. Save results/east_residual.png.
trend = slope * t +intercept

residual = east - trend

plt.plot(t, residual, ".", markersize=2)
#plt.plot(t, trend, "-")
plt.xlabel("Year")
plt.ylabel("East Position (mm)")
plt.title("POMM East Pos")
plt.savefig("results/east_residual")
#plt.show()
plt.close()

# Step 7. Print the standard deviation of east and of residual.
print("std of raw east:", np.std(east))
print("std of detrended east:", np.std(residual))

# Step 8. Add assert checks for the slope and the residual standard deviation.

# ---------------------------------------------------------------- Homework

# H1. Write detrend(t, x) and test it on hand-worked examples.


# H2. Detrend the North component with your function. Save results/north_residual.png.


# H3. Divide the Lab 07 offsets by your standard deviations.


# H4. Read data/CRBT.NA.tenv3 and keep the days from 2005.0 onward. Detrend east and north
#     with your function. Plot both residuals. Save results/crbt_residual.png.
