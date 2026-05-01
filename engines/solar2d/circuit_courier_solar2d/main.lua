display.setStatusBar(display.HiddenStatusBar)

local player = display.newCircle(120, 120, 18)
player:setFillColor(0.1, 0.65, 1.0)

local gate = display.newCircle(850, 430, 30)
gate:setFillColor(0.1, 0.75, 0.35, 0.35)
gate.strokeWidth = 4
gate:setStrokeColor(0.4, 1.0, 0.6)

local score = 0
local scoreToWin = 8
local keys = {}
local pickups = {}
local hazards = {}
local scoreText = display.newText("Energy 0/8", 130, 34, native.systemFontBold, 24)
local statusText = display.newText("Collect energy, avoid hazards, reach the gate.", 260, 64, native.systemFont, 18)

local function addPickup(x, y)
	local pickup = display.newCircle(x, y, 12)
	pickup:setFillColor(1.0, 0.82, 0.08)
	pickups[#pickups + 1] = pickup
end

local function addHazard(x, y)
	local hazard = display.newPolygon(x, y, { 0, -22, 24, 20, -24, 20 })
	hazard:setFillColor(0.95, 0.2, 0.16)
	hazards[#hazards + 1] = hazard
end

for _, point in ipairs({ {230, 140}, {360, 260}, {520, 180}, {650, 360}, {790, 250}, {180, 380}, {430, 420}, {720, 120} }) do
	addPickup(point[1], point[2])
end

for _, point in ipairs({ {340, 340}, {590, 260}, {760, 390} }) do
	addHazard(point[1], point[2])
end

local function distanceSquared(a, b)
	local dx = a.x - b.x
	local dy = a.y - b.y
	return dx * dx + dy * dy
end

local function updateHud(message)
	scoreText.text = "Energy " .. score .. "/" .. scoreToWin
	if message then
		statusText.text = message
	end
end

local function onKey(event)
	keys[event.keyName] = event.phase == "down"
	if event.phase == "down" and event.keyName == "r" then
		score = 0
		updateHud("Score reset.")
	end
	return false
end

local function onFrame(event)
	local dt = event.time / 1000
	local speed = 4.3
	local dx = 0
	local dy = 0
	if keys.a or keys.left then dx = dx - speed end
	if keys.d or keys.right then dx = dx + speed end
	if keys.w or keys.up then dy = dy - speed end
	if keys.s or keys.down then dy = dy + speed end
	player.x = math.max(32, math.min(928, player.x + dx))
	player.y = math.max(32, math.min(508, player.y + dy))

	for index = #pickups, 1, -1 do
		local pickup = pickups[index]
		if distanceSquared(player, pickup) < 32 * 32 then
			display.remove(pickup)
			table.remove(pickups, index)
			score = score + 1
			updateHud()
		end
	end

	for _, hazard in ipairs(hazards) do
		hazard.rotation = hazard.rotation + 90 * dt
		if distanceSquared(player, hazard) < 36 * 36 then
			score = math.max(0, score - 1)
			updateHud("Hazard hit.")
		end
	end

	if distanceSquared(player, gate) < 44 * 44 then
		if score >= scoreToWin then
			updateHud("Delivery complete.")
		else
			updateHud("Collect " .. (scoreToWin - score) .. " more energy.")
		end
	end
end

Runtime:addEventListener("key", onKey)
Runtime:addEventListener("enterFrame", onFrame)
