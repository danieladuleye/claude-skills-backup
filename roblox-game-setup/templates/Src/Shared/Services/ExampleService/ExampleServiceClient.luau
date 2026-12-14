--!strict
----------------------------------------------------------------
-- Example client — sends intent and shows the server's answer.
----------------------------------------------------------------
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Networker = require(ReplicatedStorage.Packages.Networker)
local Scythe = require(ReplicatedStorage.Packages.Scythe)
local Utils = require(script.Parent.ExampleServiceUtils)

local ExampleServiceClient = {}
local janitor: Scythe.Scope
local network: Networker.Client

-- Called by the server through Networker.
function ExampleServiceClient.ExampleWelcome(_self: unknown, text: string)
	print(`[Example] {text}`)
end

function ExampleServiceClient.Init()
	janitor = Scythe.scope()
	network = Networker.client.new(Utils.NETWORK_TAG, ExampleServiceClient)
	Scythe.add(janitor, function()
		network:destroy()
	end)
end

function ExampleServiceClient.Start()
	network:fire("ExampleHello", "hi")
end

function ExampleServiceClient.Destroy()
	if Scythe.isAlive(janitor) then
		Scythe.destroy(janitor)
	end
end

return ExampleServiceClient
