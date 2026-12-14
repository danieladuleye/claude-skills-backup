--!strict
----------------------------------------------------------------
-- Config validation — fail at startup with an actionable message.
----------------------------------------------------------------
local GameConfig = require(script.Parent.GameConfig)

local ValidateConfigs = {}

local function expectPositive(path: string, value: number)
	if value ~= value or value <= 0 or value == math.huge then
		error(`[Config] {path} must be a finite number above 0, got {value}`, 0)
	end
end

function ValidateConfigs.Validate()
	expectPositive("Example.helloCooldown", GameConfig.Example.helloCooldown)
end

return ValidateConfigs
