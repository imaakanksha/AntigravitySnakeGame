"""
Neon Snake Game - Python Implementation with PyScript
A retro-modern Snake game built entirely in Python for the browser.
"""

import random
import math
from js import (
    document, window, requestAnimationFrame, 
    localStorage, console, performance
)
from pyodide.ffi import create_proxy


# Game Configuration
class Config:
    GRID_SIZE = 30
    TILE_SIZE = 20
    INITIAL_SPEED = 150
    SPEED_INCREMENT = 5
    SCORE_PER_FOOD = 10
    SPEED_UP_EVERY = 50


class Snake:
    """Manages the snake's position, movement, and collision detection."""
    
    def __init__(self, grid_size):
        self.grid_size = grid_size
        center = grid_size // 2
        self.body = [
            {"x": center, "y": center},
            {"x": center - 1, "y": center},
            {"x": center - 2, "y": center}
        ]
        self.direction = {"x": 1, "y": 0}
        self.next_direction = {"x": 1, "y": 0}
    
    def get_head(self):
        """Returns the head position of the snake."""
        return self.body[0]
    
    def get_body(self):
        """Returns the entire snake body."""
        return self.body
    
    def set_direction(self, new_direction):
        """Sets the next direction (prevents 180-degree turns)."""
        if (new_direction["x"] == -self.direction["x"] and 
            new_direction["y"] == -self.direction["y"]):
            return  # Ignore opposite direction
        self.next_direction = new_direction
    
    def move(self):
        """Moves the snake one step in the current direction."""
        self.direction = self.next_direction.copy()
        head = self.get_head()
        new_head = {
            "x": head["x"] + self.direction["x"],
            "y": head["y"] + self.direction["y"]
        }
        self.body.insert(0, new_head)
        return new_head
    
    def grow(self):
        """Snake grows (doesn't remove tail on next move)."""
        pass  # Growth happens by not removing tail
    
    def remove_tail(self):
        """Removes the last segment of the snake."""
        if len(self.body) > 0:
            self.body.pop()
    
    def check_wall_collision(self):
        """Checks if snake hit a wall."""
        head = self.get_head()
        return (head["x"] < 0 or head["x"] >= self.grid_size or
                head["y"] < 0 or head["y"] >= self.grid_size)
    
    def check_self_collision(self):
        """Checks if snake hit itself."""
        head = self.get_head()
        return any(
            segment["x"] == head["x"] and segment["y"] == head["y"]
            for segment in self.body[1:]
        )


class Food:
    """Manages food spawning and position."""
    
    def __init__(self, grid_size):
        self.grid_size = grid_size
        self.position = {"x": 0, "y": 0}
    
    def spawn(self, snake_body):
        """Spawns food at a random position not occupied by the snake."""
        valid_position = False
        while not valid_position:
            self.position = {
                "x": random.randint(0, self.grid_size - 1),
                "y": random.randint(0, self.grid_size - 1)
            }
            valid_position = not any(
                segment["x"] == self.position["x"] and 
                segment["y"] == self.position["y"]
                for segment in snake_body
            )
    
    def get_position(self):
        """Returns the current food position."""
        return self.position


class GameManager:
    """Core game loop, state management, rendering, and DOM updates."""
    
    def __init__(self):
        # DOM Elements
        self.canvas = document.getElementById("gameCanvas")
        self.ctx = self.canvas.getContext("2d")
        self.score_element = document.getElementById("score")
        self.high_score_element = document.getElementById("highScore")
        self.speed_element = document.getElementById("speed")
        self.final_score_element = document.getElementById("finalScore")
        self.welcome_screen = document.getElementById("welcomeScreen")
        self.game_over_screen = document.getElementById("gameOverScreen")
        self.pause_screen = document.getElementById("pauseScreen")
        
        # Game State
        self.snake = None
        self.food = None
        self.score = 0
        self.high_score = self.load_high_score()
        self.speed = Config.INITIAL_SPEED
        self.is_playing = False
        self.is_paused = False
        self.last_update_time = 0
        self.animation_frame = None
        
        # Particle effects
        self.particles = []
        
        # Initialize
        self.setup_event_listeners()
        self.high_score_element.textContent = str(self.high_score)
    
    def setup_event_listeners(self):
        """Sets up all event listeners."""
        start_btn = document.getElementById("startBtn")
        restart_btn = document.getElementById("restartBtn")
        
        start_btn.addEventListener("click", create_proxy(self.start_game))
        restart_btn.addEventListener("click", create_proxy(self.restart_game))
        document.addEventListener("keydown", create_proxy(self.handle_keypress))
    
    def start_game(self, event=None):
        """Starts a new game."""
        self.reset_game()
        self.hide_overlay(self.welcome_screen)
        self.is_playing = True
        self.is_paused = False
        self.last_update_time = performance.now()
        self.game_loop()
    
    def restart_game(self, event=None):
        """Restarts the game after game over."""
        self.hide_overlay(self.game_over_screen)
        self.start_game()
    
    def reset_game(self):
        """Resets game state to initial values."""
        self.snake = Snake(Config.GRID_SIZE)
        self.food = Food(Config.GRID_SIZE)
        self.food.spawn(self.snake.get_body())
        self.score = 0
        self.speed = Config.INITIAL_SPEED
        self.particles = []
        self.update_score()
        self.update_speed()
    
    def game_loop(self, current_time=0):
        """Main game loop."""
        if not self.is_playing or self.is_paused:
            return
        
        time_since_last_update = current_time - self.last_update_time
        
        if time_since_last_update < self.speed:
            self.animation_frame = requestAnimationFrame(create_proxy(self.game_loop))
            return
        
        self.last_update_time = current_time
        
        self.update()
        self.render()
        
        self.animation_frame = requestAnimationFrame(create_proxy(self.game_loop))
    
    def update(self):
        """Updates game state."""
        # Move snake
        new_head = self.snake.move()
        
        # Check collisions
        if self.snake.check_wall_collision() or self.snake.check_self_collision():
            self.game_over()
            return
        
        # Check food collision
        food_pos = self.food.get_position()
        if new_head["x"] == food_pos["x"] and new_head["y"] == food_pos["y"]:
            self.eat_food()
        else:
            self.snake.remove_tail()
        
        # Update particles
        self.update_particles()
    
    def render(self):
        """Renders the game on canvas."""
        # Clear canvas
        self.ctx.fillStyle = "hsl(250, 30%, 8%)"
        self.ctx.fillRect(0, 0, self.canvas.width, self.canvas.height)
        
        # Draw grid
        self.draw_grid()
        
        # Draw particles
        self.draw_particles()
        
        # Draw food
        self.draw_food()
        
        # Draw snake
        self.draw_snake()
    
    def draw_grid(self):
        """Draws subtle grid lines."""
        self.ctx.strokeStyle = "rgba(255, 255, 255, 0.03)"
        self.ctx.lineWidth = 1
        
        for i in range(Config.GRID_SIZE + 1):
            pos = i * Config.TILE_SIZE
            # Vertical lines
            self.ctx.beginPath()
            self.ctx.moveTo(pos, 0)
            self.ctx.lineTo(pos, self.canvas.height)
            self.ctx.stroke()
            # Horizontal lines
            self.ctx.beginPath()
            self.ctx.moveTo(0, pos)
            self.ctx.lineTo(self.canvas.width, pos)
            self.ctx.stroke()
    
    def draw_food(self):
        """Draws the food with pulsating glow."""
        food_pos = self.food.get_position()
        x = food_pos["x"] * Config.TILE_SIZE
        y = food_pos["y"] * Config.TILE_SIZE
        
        # Pulsating effect
        pulse_size = math.sin(performance.now() / 200) * 3 + 15
        
        self.ctx.shadowBlur = 30
        self.ctx.shadowColor = "hsl(140, 100%, 60%)"
        self.ctx.fillStyle = "hsl(140, 100%, 60%)"
        self.ctx.beginPath()
        self.ctx.arc(
            x + Config.TILE_SIZE / 2,
            y + Config.TILE_SIZE / 2,
            pulse_size,
            0,
            math.pi * 2
        )
        self.ctx.fill()
        self.ctx.shadowBlur = 0
    
    def draw_snake(self):
        """Draws the snake with gradient and glow."""
        body = self.snake.get_body()
        
        for index, segment in enumerate(body):
            x = segment["x"] * Config.TILE_SIZE
            y = segment["y"] * Config.TILE_SIZE
            
            # Color gradient from head to tail
            hue = 180 + (index / len(body)) * 90
            brightness = 60 - (index / len(body)) * 10
            
            # Glow for head
            if index == 0:
                self.ctx.shadowBlur = 20
                self.ctx.shadowColor = f"hsl({hue}, 100%, {brightness}%)"
            else:
                self.ctx.shadowBlur = 5
            
            # Draw segment
            self.ctx.fillStyle = f"hsl({hue}, 100%, {brightness}%)"
            self.ctx.fillRect(
                x + 2, y + 2,
                Config.TILE_SIZE - 4,
                Config.TILE_SIZE - 4
            )
            
            # Highlight
            self.ctx.fillStyle = f"hsla({hue}, 100%, 80%, 0.3)"
            self.ctx.fillRect(x + 2, y + 2, Config.TILE_SIZE - 4, 4)
        
        self.ctx.shadowBlur = 0
    
    def draw_particles(self):
        """Draws particle effects."""
        for particle in self.particles:
            self.ctx.fillStyle = f"hsla({particle['hue']}, 100%, 60%, {particle['alpha']})"
            self.ctx.beginPath()
            self.ctx.arc(
                particle["x"] * Config.TILE_SIZE + Config.TILE_SIZE / 2,
                particle["y"] * Config.TILE_SIZE + Config.TILE_SIZE / 2,
                particle["size"],
                0,
                math.pi * 2
            )
            self.ctx.fill()
    
    def handle_keypress(self, event):
        """Handles keyboard input."""
        if not self.is_playing:
            return
        
        key = event.code
        
        # Pause/Resume
        if key in ["Space", "KeyP"]:
            event.preventDefault()
            self.toggle_pause()
            return
        
        if self.is_paused:
            return
        
        # Movement keys
        key_map = {
            "ArrowUp": {"x": 0, "y": -1},
            "ArrowDown": {"x": 0, "y": 1},
            "ArrowLeft": {"x": -1, "y": 0},
            "ArrowRight": {"x": 1, "y": 0},
            "KeyW": {"x": 0, "y": -1},
            "KeyS": {"x": 0, "y": 1},
            "KeyA": {"x": -1, "y": 0},
            "KeyD": {"x": 1, "y": 0}
        }
        
        if key in key_map:
            event.preventDefault()
            self.snake.set_direction(key_map[key])
    
    def toggle_pause(self):
        """Toggles pause state."""
        self.is_paused = not self.is_paused
        
        if self.is_paused:
            self.show_overlay(self.pause_screen)
        else:
            self.hide_overlay(self.pause_screen)
            self.last_update_time = performance.now()
            self.game_loop()
    
    def eat_food(self):
        """Handles food collection."""
        self.score += Config.SCORE_PER_FOOD
        self.update_score()
        
        # Create particles
        self.create_particles()
        
        # Increase speed
        if self.score % Config.SPEED_UP_EVERY == 0:
            self.speed = max(50, self.speed - Config.SPEED_INCREMENT)
            self.update_speed()
        
        # Update high score
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
            self.high_score_element.textContent = str(self.high_score)
        
        # Spawn new food
        self.food.spawn(self.snake.get_body())
    
    def create_particles(self):
        """Creates particle effects when eating food."""
        food_pos = self.food.get_position()
        for _ in range(8):
            self.particles.append({
                "x": food_pos["x"] + random.random() - 0.5,
                "y": food_pos["y"] + random.random() - 0.5,
                "size": random.random() * 4 + 2,
                "alpha": 1.0,
                "hue": 140,
                "decay": 0.02 + random.random() * 0.02
            })
    
    def update_particles(self):
        """Updates and removes expired particles."""
        self.particles = [
            p for p in self.particles
            if (p.update({"alpha": p["alpha"] - p["decay"]}) or True) and p["alpha"] > 0
        ]
        for p in self.particles:
            p["alpha"] -= p["decay"]
            p["size"] *= 0.95
    
    def update_score(self):
        """Updates score display."""
        self.score_element.textContent = str(self.score)
    
    def update_speed(self):
        """Updates speed display."""
        speed_multiplier = round(Config.INITIAL_SPEED / self.speed, 1)
        self.speed_element.textContent = f"{speed_multiplier}x"
    
    def game_over(self):
        """Handles game over state."""
        self.is_playing = False
        self.final_score_element.textContent = str(self.score)
        self.show_overlay(self.game_over_screen)
    
    def load_high_score(self):
        """Loads high score from localStorage."""
        try:
            return int(localStorage.getItem("highScore") or "0")
        except:
            return 0
    
    def save_high_score(self):
        """Saves high score to localStorage."""
        localStorage.setItem("highScore", str(self.high_score))
    
    def show_overlay(self, overlay):
        """Shows an overlay screen."""
        overlay.classList.remove("hidden")
    
    def hide_overlay(self, overlay):
        """Hides an overlay screen."""
        overlay.classList.add("hidden")


# Initialize the game
game = GameManager()
console.log("Neon Snake game initialized! Click 'Start Game' to play.")
