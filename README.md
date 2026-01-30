# 🐍 Neon Snake - Python Game

A beautiful, retro-modern **Snake game** built entirely with **Python** using **PyScript** for browser deployment. Features stunning neon aesthetics, smooth gameplay, and persistent high scores.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![PyScript](https://img.shields.io/badge/PyScript-2024.1.1-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- 🎮 **Classic Snake gameplay** with grid-based movement
- 🐍 **Class-based Python architecture** (Snake, Food, GameManager)
- 🎨 **Retro-modern neon design** with glassmorphism effects
- ⌨️ **Dual controls**: Arrow keys or WASD
- 📊 **Real-time scoring** with localStorage high score persistence
- ⚡ **Progressive difficulty** - speed increases as you score
- 🎯 **Smooth 60 FPS rendering** using Canvas API
- 💾 **GitHub Pages ready** - deploy for free!

## 🚀 Quick Start

### Run Locally

1. **Clone or download** this repository
2. **Open `index.html`** in a modern web browser
3. **Play!** No installation or build step required

```bash
# Simply open the file
start index.html  # Windows
open index.html   # macOS
xdg-open index.html  # Linux
```

### Using a Local Server (Recommended)

For best performance, use a local HTTP server:

```bash
# Python 3
python -m http.server 8000

# Node.js
npx http-server

# Then visit: http://localhost:8000
```

## 🌐 Deploy to GitHub Pages

### Method 1: Direct Upload

1. Create a new GitHub repository
2. Upload all files (`index.html`, `main.py`, `style.css`, `README.md`)
3. Go to **Settings** → **Pages**
4. Set **Source** to `main` branch, `/ (root)` folder
5. Click **Save**
6. Your game will be live at `https://yourusername.github.io/repository-name/`

### Method 2: Using GitHub Actions (Automated)

1. Push your code to GitHub:
```bash
git init
git add .
git commit -m "Initial commit: Neon Snake game"
git branch -M main
git remote add origin https://github.com/yourusername/snake-game.git
git push -u origin main
```

2. Enable GitHub Pages in repository settings
3. The game deploys automatically on every push!

## 📁 File Structure

```
snake-pyscript/
├── index.html      # Main HTML with PyScript integration
├── main.py         # Python game logic (Snake, Food, GameManager classes)
├── style.css       # Retro-modern styling with neon effects
└── README.md       # This file
```

## 🎮 How to Play

- **Move**: Arrow keys (↑ ↓ ← →) or WASD
- **Pause**: Space or P
- **Goal**: Collect glowing food to grow longer
- **Avoid**: Hitting walls or yourself
- **Challenge**: Speed increases every 50 points!

## 🏗️ Architecture

### Python Classes

**`Snake`** - Manages snake position, movement, and collision detection
- `move()` - Moves snake in current direction
- `set_direction()` - Updates direction (prevents 180° turns)
- `check_wall_collision()` - Detects wall hits
- `check_self_collision()` - Detects self-collision

**`Food`** - Handles food spawning and positioning
- `spawn()` - Places food at valid random positions
- `get_position()` - Returns current food coordinates

**`GameManager`** - Core game loop, rendering, and state management
- `game_loop()` - Main update/render loop using requestAnimationFrame
- `update()` - Updates game state (movement, collisions, scoring)
- `render()` - Draws snake, food, grid, and particles on canvas
- `handle_keypress()` - Processes keyboard input

## 🎨 Design Philosophy

**Retro-Modern Aesthetic**:
- Dark gradient backgrounds (deep purple/blue tones)
- Neon colors (cyan, green, pink, purple)
- Glassmorphism UI panels
- Smooth micro-animations
- Pulsating glow effects

## 🛠️ Technologies

- **Python 3.11+** - Game logic
- **PyScript 2024.1.1** - Browser runtime
- **HTML5 Canvas** - Rendering
- **CSS3** - Styling with modern features
- **LocalStorage API** - High score persistence

## 📝 License

MIT License - Feel free to use, modify, and distribute!

## 🤝 Contributing

Contributions welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 🎯 Future Enhancements

- [ ] Sound effects and background music
- [ ] Multiple difficulty levels
- [ ] Power-ups and special items
- [ ] Leaderboard with online sync
- [ ] Mobile touch controls
- [ ] Multiplayer mode

---

**Made with ❤️ using Python & PyScript**

Enjoy the game! 🐍✨
