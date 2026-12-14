--!strict
----------------------------------------------------------------
-- Client entry — start the client services.
----------------------------------------------------------------
-- The client displays server state and sends player intent; the server makes final decisions.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ModuleLoader = require(ReplicatedStorage:WaitForChild("Packages").ModuleLoader)

-- Same lifecycle as the server. WAIT_FOR_SERVER waits for server setup before starting.
ModuleLoader.ChangeSettings({ FOLDER_SEARCH_DEPTH = 2, WAIT_FOR_SERVER = true, VERBOSE_LOADING = true })
ModuleLoader.StartCustom(function(_container: Instance, module: ModuleScript): boolean
	return string.match(module.Name, "ServiceClient$") ~= nil
end, ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Services"))
