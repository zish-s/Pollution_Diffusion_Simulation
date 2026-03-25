import numpy as np
from numpy import random
import matplotlib.pyplot as plt

#make a grid, with each cell representing how much pollution there is
#diffuse the polln, add wind, emission through sources
#now make diff grids for diff sources summing them up to equal to grid 
#the pollution sources are:
# 1. R = Industrial polln (largly contributed by construction dust particulate matters)
# 2. G = Traffic polln (vehicular emissions)
# 3. B = Urban/Domestic waste (coal, fossil fuels burning etc)

size = 80
grid  = np.zeros((size,size))  #80*80 grid
decay = 0.99 #keep it in a range 
Q = 10 #emission rate, source strength

grid[40][40] = 10 #polln contributed by one of the sources
starting_source = grid[40][40] 

#start with applying diffusion on the polluted cell
#high concn ---> low concn
def diffuse(grid, D):
    grid_new = grid.copy()

    for i in range(1, size-1):
        for j in range(1,size-1):
            grid_new[i][j] = grid[i][j] + D*(grid[i+1][j] + grid[i-1][j] + grid[i][j+1] + grid[i][j-1] - 4 * grid[i][j] )
    return grid_new


#add wind/advection 
def wind(grid, wind_x, wind_y):
    grid_new = grid.copy()

    grid_new[:,1:] += wind_x * (grid[:, :-1] - grid[:, 1:]) #neighbour-current
    grid_new[1:,:] += wind_y * (grid[:-1,:] - grid[1:, :])

    return grid_new

def add_source(grid, x, y, Q, t, duration):
    if t < duration:
        grid[x][y] += Q
    return grid


plt.ion()

duration = 200

img = plt.imshow(grid, cmap='inferno', vmin=0, vmax=50)
plt.colorbar(img)

for t in range(duration):
    
    grid = diffuse(grid, 0.3)       
    grid = wind(grid, 0, 0)  
    grid = add_source(grid,25,25,Q,t,duration)  #continuous polln emission over starting_source
    grid *= decay                  
    
    img.set_data(grid)
    plt.pause(0.05)

plt.ioff()
plt.show()