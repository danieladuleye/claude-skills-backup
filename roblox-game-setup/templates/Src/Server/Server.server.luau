--!strict
----------------------------------------------------------------
-- Server entry — validate configs, then start the server services.
----------------------------------------------------------------
-- Server authority: the server decides game rules and results. Keep those rules in services;
-- this file only checks configs and starts services.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ValidateConfigs = require(ReplicatedStorage.Shared.Modules.Configs.ValidateConfigs)
local ModuleLoader = require(ReplicatedStorage.Packages.ModuleLoader)

-- ModuleLoader requires every service, calls each Init, then each Start once every Init has
-- finished. LoaderPriority in each .meta.json sets the order (higher loads first). Depth 2 reaches
-- the service folders; the name check skips Utils modules and tests.
ValidateConfigs.Validate()
ModuleLoader.ChangeSettings({ FOLDER_SEARCH_DEPTH = 2, VERBOSE_LOADING = true })
ModuleLoader.StartCustom(function(_container: Instance, module: ModuleScript): boolean
	return string.match(module.Name, "ServiceServer$") ~= nil
end, script.Parent.Services)
