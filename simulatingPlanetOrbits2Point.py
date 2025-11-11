from skyfield.api import load, Topos
import matplotlib.pyplot as plt

# Load up the starship!
planets = load('de421.bsp')
earth = planets['earth']
ts = load.timescale()

# Set the coordinates for our spaceship (we're in San Francisco, CA)
location = earth + Topos('37.7749 N', '122.4194 W')

# Time travel to the future!
time = ts.utc(2024, 7, 19, 23, 0, 0)

# Spotting Jupiter and Venus from our spaceship
neptune = location.at(time).observe(planets['neptune barycenter']).apparent()
uranus = location.at(time).observe(planets['uranus barycenter']).apparent()
saturn = location.at(time).observe(planets['saturn barycenter']).apparent()
jupiter = location.at(time).observe(planets['jupiter barycenter']).apparent()
mars = location.at(time).observe(planets['mars barycenter']).apparent()
venus = location.at(time).observe(planets['venus barycenter']).apparent()
mercury = location.at(time).observe(planets['mercury barycenter']).apparent()
pluto = location.at(time).observe(planets['pluto barycenter']).apparent()

# Time to plot a map of the stars!
plt.figure(figsize=(10, 10))

# This where I ploted the planets 
plt.scatter(pluto.altaz()[0].degrees,pluto.altaz()[1].degrees, label = 'PLUTO', color = 'cyan')
plt.scatter(neptune.altaz()[0].degrees, neptune.altaz()[1].degrees, label = 'Neptune', color = 'blue')
plt.scatter(uranus.altaz()[0].degrees, uranus.altaz()[1].degrees,label= 'Uranus', color = 'green')
plt.scatter(saturn.altaz()[0].degrees, saturn.altaz()[1].degrees, label='Saturn', color='brown')
plt.scatter(jupiter.altaz()[0].degrees, jupiter.altaz()[1].degrees, label='Jupiter', color='black')
plt.scatter(mars.altaz()[0].degrees, mars.altaz()[1].degrees, label = 'Mars', color='red')
# And there's Venus, glowing softly in yellow!
plt.scatter(venus.altaz()[0].degrees, venus.altaz()[1].degrees, label='Venus', color='yellow')
plt.scatter(mercury.altaz()[0].degrees, mercury.altaz()[1].degrees, label='Mercury', color='gray')

# Let's label our star map
plt.xlabel('Azimuth (degrees)')
plt.ylabel('Altitude (degrees)')
plt.title('Star Map: San Francisco, 19 July 2024')

# Don't forget the legend!
plt.legend()

# Grid on for easy navigation
plt.grid(True)

# Showtime!
plt.show()
