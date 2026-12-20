# The Curiosity Lab

![The Curiosity Lab splash screen](screenshots/splash.jpg)

Science experiments for curious minds: **guess first, then change things and watch what happens!** 64 hands-on experiments in maths, physics, chemistry, and Earth and space, for curious 10 to 12 year olds and anyone older.

![The home page of The Curiosity Lab, showing nine experiment cards](screenshots/home.png)

## How every experiment works

1. **Guess**: make a prediction before you know the answer.
2. **Explore**: drag the sliders, watch the picture and graph, and beat the challenges.
3. **Go further**: find the best shape, race glow sticks, hunt for eclipses. Each experiment has its own third step.
4. **Why?**: what is going on, in plain words, and something to try at home.

![The Sheep Pen experiment: a fence slider, the pen seen from above and a graph](screenshots/sheep-pen.png)

![Chasing the Shadow: the eclipse finder showing the path of the 22 July 2028 eclipse](screenshots/eclipse-finder.png)

## The experiments

| Group | |
|---|---|
| **Earth, Space & Nature** | The Moon's phases, tides, eclipses, starlight, mirages, glaciers, earthquakes, auroras and more |
| **Maths & Chance** | The sheep pen, the pizza question, the three doors, the birthday surprise, sunflower spirals and more |
| **Physics** | Swings, parachutes, the Doppler effect, Newton's cannonball, two mirrors, coloured lights and more |
| **Chemistry** | The fizzy volcano, red cabbage rainbows, salty ice, fireworks, the candle under a jar and more |

## Install

### Windows
Download **JJ-The-Curiosity-Lab.exe** from the [Releases](../../releases) page and run it. Nothing to install. It works without an internet connection.

The program isn't code-signed, so Windows may show "Windows protected your PC" the first time: choose **More info**, then **Run anyway**.

### From the script
You need Python 3 with these packages (Windows):

```
py -m pip install -r requirements.txt
py "THE CURIOSITY LAB_v1-2-W.py"
```

To build the EXE yourself: `py -m pip install pyinstaller`, then run `build_exe.bat`.

## Credits

- Jupiter's aurora: NASA, ESA, J. Nichols (ESA/Hubble video [heic1613a](https://esahubble.org/videos/heic1613a/), CC BY 4.0), cropped and made into a GIF.
- World map outlines: [Natural Earth](https://www.naturalearthdata.com/) (public domain).
- The 22 July 2028 eclipse uses Besselian elements from [EclipseWise](https://eclipsewise.com/) (Fred Espenak). Other eclipses are computed with the methods in Jean Meeus, *Astronomical Algorithms*, so their paths can be some tens of kilometres out.
- Many of the pictures and animations are AI-generated illustrations. They're there to tell the story, and aren't to scale.

## Licence

[MIT](LICENSE), © 2026 JELLY-JAZZ SOFTWARE. The third-party material above keeps its own terms.
