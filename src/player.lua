local player = {}

function player.load()
	player.x = 100
	player.y = 300
	player.speed = 2
	player.sprite = love.graphics.newImage("assets/img/player-ship.png")
end

function player.update()
	if love.keyboard.isDown("left") then
		player.x = player.x - player.speed
	elseif love.keyboard.isDown("right") then
		player.x = player.x + player.speed
	end
end

function player.draw()
	-- Render Player Sprite
	love.graphics.draw(player.sprite, player.x, player.y)
end

return player
