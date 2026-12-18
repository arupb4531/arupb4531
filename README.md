<img src="https://raw.githubusercontent.com/arupb4531/arupb4531/main/assets/dusk.svg" width="100%" alt="Arup Biswas · Creative coding and web development · ITER, SOA, Bhubaneswar, India">

<p align="center">
  <strong>Open to software development internships</strong>　 · 　<a href="mailto:arupb4531@gmail.com">arupb4531@gmail.com</a>　 · 　<a href="https://www.linkedin.com/in/arup-biswas-a50261255/">LinkedIn</a>　 · 　<a href="https://github.com/arupb4531?tab=repositories">All repositories ↗</a>
</p>

I’m **Arup**, a B.Tech Computer Science student at ITER, Siksha ‘O’ Anusandhan. I like building tools that let people play with images, motion and sound. Lately I’ve been exploring how much visual detail I can keep while making a browser animation run smoothly.

<p align="center"><a href="#selected-builds">Project gallery</a>　 / 　<a href="https://github.com/arupb4531/arupb4531/blob/main/game/1.md">Play Star Courier</a>　 / 　<a href="#how-pixels-become-characters">ASCII challenge</a></p>

## Selected builds

<table>
<tr>
<td width="50%" valign="top">
<a href="https://traceborn.vercel.app/"><img src="https://raw.githubusercontent.com/arupb4531/arupb4531/main/assets/traceborn.jpg" width="100%" alt="A blue neon lion in the Traceborn tracing studio"></a>
<h3>01　Traceborn</h3>
<p>The best moment is halfway through the reveal, when the lion’s mane is still a scattering of blue lines. Drag the timeline back to catch it.</p>
<p><code>Canvas 2D · JavaScript</code></p>
<a href="https://traceborn.vercel.app/"><b>Trace a photo ↗</b></a> · <a href="https://github.com/arupb4531/Traceborn">Code</a>
</td>
<td width="50%" valign="top">
<a href="https://ascii-motion-six.vercel.app/"><img src="https://raw.githubusercontent.com/arupb4531/arupb4531/main/assets/ascii-motion.jpg" width="100%" alt="ASCII Motion timeline and a multicolored wave drawn with characters"></a>
<h3>02　ASCII Motion</h3>
<p>Split view makes it easy to see which details survive the conversion. Pause the demo and increase the font size until the wave starts to break apart.</p>
<p><code>Canvas · Video</code></p>
<a href="https://ascii-motion-six.vercel.app/"><b>Edit a clip ↗</b></a> · <a href="https://github.com/arupb4531/ASCII-Motion">Code</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://cosmic-love-navy.vercel.app/"><img src="https://raw.githubusercontent.com/arupb4531/arupb4531/main/assets/cosmic-love.jpg" width="100%" alt="A spiral galaxy made of thousands of multilingual phrases"></a>
<h3>03　Cosmic Love</h3>
<p>From a distance, the words look like stardust. Zoom in and you can read “I love you” in 117 languages. Try searching for Bengali.</p>
<p><code>Three.js · GLSL</code></p>
<a href="https://cosmic-love-navy.vercel.app/"><b>Fly through the galaxy ↗</b></a> · <a href="https://github.com/arupb4531/Cosmic-Love">Code</a>
</td>
<td width="50%" valign="top">
<a href="https://acii-mog.vercel.app/"><img src="https://raw.githubusercontent.com/arupb4531/arupb4531/main/assets/ascii-mog.jpg" width="100%" alt="The ASCII MOG studio showing a ringed planet built from text"></a>
<h3>04　ASCII MOG</h3>
<p>Saturn’s rings are a good test of how few characters an image needs. Lower the density, check Compare, then try the Wave effect.</p>
<p><code>JavaScript · GIF</code></p>
<a href="https://acii-mog.vercel.app/"><b>Animate an image ↗</b></a> · <a href="https://github.com/arupb4531/ASCII-MOG">Code</a>
</td>
</tr>
</table>

| More projects | What to try | Demo |
| :--- | :--- | :---: |
| [KisanKart](https://github.com/arupb4531/KisanKart) | Browse a marketplace connecting farmers directly with buyers. | [Visit ↗](https://kisan-kart-rosy-beta.vercel.app/) |
| [Ashen Oracle](https://github.com/arupb4531/Ashen-Oracle) | Pick a guide and ask about a boss fight, equipment or game lore. | [Ask ↗](https://ashen-oracle.vercel.app/) |
| [Afosity Music](https://github.com/arupb4531/Afosity-Music) | Search for an artist and discover something to play next. | [Listen ↗](https://afosity-music.vercel.app/) |

## Star Courier　·　Contribution flight

<a href="https://github.com/arupb4531/arupb4531/blob/main/game/1.md"><img src="https://raw.githubusercontent.com/arupb4531/arupb4531/main/assets/flight.svg" width="100%" alt="Animated spacecraft following my weekly contribution peaks. Select to play Star Courier."></a>

**[▶ Play Star Courier](https://github.com/arupb4531/arupb4531/blob/main/game/1.md)**　 · 　Three puzzles, one delivery. Pick a launch port, decode the relay and save enough fuel to land.

The ship follows my most active day each week and cruises down the middle during quiet weeks. A [Python script](https://github.com/arupb4531/arupb4531/blob/main/tools/flight.py) redraws the route daily from GitHub’s public contribution data.

## How pixels become characters

<a href="https://acii-mog.vercel.app/"><img src="https://raw.githubusercontent.com/arupb4531/arupb4531/main/assets/planet-scan.svg" width="100%" alt="A moving scanner converts an illustrated Saturn into a grid of ASCII characters"></a>

**Which character makes the brightest highlight on a dark background?**　`.`　`+`　`@`

<details>
<summary>Reveal the answer and try a line of code</summary>

**`@`** usually covers the most space with ink. Use a pale font on a dark canvas and it looks brighter than a dot. A row of symbols ordered by coverage is called a character ramp.

```js
const ramp = " .:-=+*#%@";
const glyph = light => ramp[Math.round(light * (ramp.length - 1))];
console.log([0, 0.25, 0.5, 0.75, 1].map(glyph).join(""));
```

Try reversing the ramp for dark text on a light background. In [ASCII MOG](https://acii-mog.vercel.app/), compare the result with the original image.

</details>

## At my desk

**Languages**　 `Java` `Python` `JavaScript` `C`  
**Web & data**　 `Django` `HTML` `CSS` `MySQL` `SQLite`  
**Creative tools**　 `Canvas 2D` `Three.js` `WebGL` `GLSL`  

<details>
<summary><b>How I made Traceborn lighter on the browser</b></summary>

The first version blurred and recolored a 1280 × 1000 canvas on every frame. I moved those effects into cached layers, limited preview playback to 24 fps and stopped the animation loop when paused.

A 640 × 500 preview draws one quarter as many pixels per frame. Pausing restores the full canvas for still exports.

[Read the renderer](https://github.com/arupb4531/Traceborn/blob/main/app.js)

</details>

<p align="center"><br><b>Working on a creative tool or looking for an intern?</b><br><a href="mailto:arupb4531@gmail.com">arupb4531@gmail.com</a>　 · 　<a href="https://www.linkedin.com/in/arup-biswas-a50261255/">Connect on LinkedIn</a></p>
