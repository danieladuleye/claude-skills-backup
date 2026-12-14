--!strict
----------------------------------------------------------------
-- Example server — the authoritative side of a sample request.
----------------------------------------------------------------
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local GameConfig = require(ReplicatedStorage.Shared.Modules.Configs.GameConfig)
local Networker = require(ReplicatedStorage.Packages.Networker)
local Scythe = require(ReplicatedStorage.Packages.Scythe)
local Utils = require(ReplicatedStorage.Shared.Services.ExampleService.ExampleServiceUtils)

local ExampleServiceServer = {}
local janitor: Scythe.Scope
local network: Networker.Server
local lastHelloAt: { [Player]: number } = {}

-- Client-callable: validate the payload, then rate-limit per player before acting.
function ExampleServiceServer.ExampleHello(_self: unknown, player: Player, message: unknown)
	local text = Utils.ParseMessage(message)
	if text == nil then
		return
	end
	local now = os.clock()
	local last = lastHelloAt[player]
	if last and now - last < GameConfig.Example.helloCooldown then
		return
	end
	lastHelloAt[player] = now
	network:fire(player, "ExampleWelcome", `Hello, {player.DisplayName}`)
end

function ExampleServiceServer.Init()
	janitor = Scythe.scope()
	network = Networker.server.new(Utils.NETWORK_TAG)
	Scythe.add(janitor, function()
		network:destroy()
	end)
	network:addClientAccess(ExampleServiceServer, {
		ExampleServiceServer.ExampleHello,
	})
end

function ExampleServiceServer.Start()
	Scythe.add(
		janitor,
		Players.PlayerRemoving:Connect(function(player: Player)
			lastHelloAt[player] = nil
		end)
	)
end

function ExampleServiceServer.Destroy()
	if Scythe.isAlive(janitor) then
		Scythe.destroy(janitor)
	end
end

return ExampleServiceServer
