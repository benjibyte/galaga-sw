local player = require("player")

function love.load()
	-- Game Window
	love.graphics.setDefaultFilter("nearest", "nearest")
	GameScale = 3
	local gameWidth = 180 * GameScale
	local gameHeight = 320 * GameScale
	love.window.setMode(gameWidth, gameHeight, { resizable = false })
	love.window.setTitle("Galaga")

	-- Player load
	player.load()
end

function love.draw()
	love.graphics.scale(GameScale, GameScale)
	player.draw()
end

function love.update()
	player.update()
end
