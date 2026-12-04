-- Copies Tackle Soccer Stars' lighting (measured 2026-11-01) into whatever place this runs in.
-- Run it in edit mode through execute_luau. Whatever was in Lighting gets moved to ServerStorage first.

local Lighting = game:GetService("Lighting")
local ServerStorage = game:GetService("ServerStorage")

local rgb = Color3.fromRGB
local SKY_A = "http://www.roblox.com/asset?id="

local LIGHTING_PROPS = {
	Ambient = rgb(108, 116, 132),
	Brightness = 2,
	ColorShift_Bottom = rgb(0, 0, 0),
	ColorShift_Top = rgb(0, 0, 0),
	EnvironmentDiffuseScale = 0.35,
	EnvironmentSpecularScale = 0.25,
	GlobalShadows = true,
	OutdoorAmbient = rgb(148, 160, 176),
	ShadowSoftness = 0.2,
	ClockTime = 10,
	GeographicLatitude = 0,
	ExposureCompensation = 0,
	LightingStyle = Enum.LightingStyle.Soft,
	PrioritizeLightingQuality = true,
	FogColor = rgb(192, 192, 192),
	FogEnd = 100000,
	FogStart = 0,
}

-- Each row is { class, name, props, children }. Order matches the source game.
local CHILDREN = {
	{ "Folder", "OldShi", {}, {
		{ "Atmosphere", "Atmosphere", { Density = 0, Offset = 0, Color = rgb(217, 255, 252), Decay = rgb(54, 90, 102), Glare = 1.3, Haze = 0.35 } },
		{ "Atmosphere", "Atmosphere", { Density = 0.3, Offset = 0.25, Color = rgb(199, 199, 199), Decay = rgb(106, 112, 125), Glare = 0, Haze = 0 } },
		{ "Sky", "Sky", {
			CelestialBodiesShown = true, MoonAngularSize = 11, MoonTextureId = "",
			SkyboxBk = SKY_A .. "58372690", SkyboxDn = SKY_A .. "58372722", SkyboxFt = SKY_A .. "58372742",
			SkyboxLf = SKY_A .. "58372777", SkyboxRt = SKY_A .. "58372794", SkyboxUp = SKY_A .. "58372812",
			SkyboxOrientation = Vector3.zero, StarCount = 0, SunAngularSize = 10, SunTextureId = "rbxasset://sky/sun.jpg",
		} },
		{ "Sky", "Sky", {
			CelestialBodiesShown = true, MoonAngularSize = 11, MoonTextureId = "rbxassetid://6444320592",
			SkyboxBk = "rbxassetid://6444884337", SkyboxDn = "rbxassetid://6444884785", SkyboxFt = "rbxassetid://6444884337",
			SkyboxLf = "rbxassetid://6444884337", SkyboxRt = "rbxassetid://6444884337", SkyboxUp = "rbxassetid://6412503613",
			SkyboxOrientation = Vector3.zero, StarCount = 3000, SunAngularSize = 11, SunTextureId = "rbxassetid://6196665106",
		} },
		{ "Atmosphere", "TackleMapAtmosphere", { Density = 0.1, Offset = 0, Color = rgb(220, 240, 255), Decay = rgb(120, 172, 214), Glare = 0, Haze = 0.25 }, nil, { TackleMapPolish = true } },
		{ "BloomEffect", "Bloom", { Enabled = true, Intensity = 0.5, Size = 50, Threshold = 2 } },
		{ "BloomEffect", "Bloom", { Enabled = true, Intensity = 1, Size = 24, Threshold = 2 } },
		{ "BlurEffect", "Blur", { Enabled = true, Size = 0 } },
		{ "BlurEffect", "BlurUI", { Enabled = true, Size = 0 } },
		{ "ColorCorrectionEffect", "ColorCorrection", { Enabled = true, Brightness = 0.2, Contrast = 0.6, Saturation = 0.4, TintColor = rgb(184, 190, 237) } },
		{ "DepthOfFieldEffect", "DepthOfField", { Enabled = true, FarIntensity = 0, FocusDistance = 0, InFocusRadius = 0, NearIntensity = 0 } },
		{ "DepthOfFieldEffect", "DepthOfField", { Enabled = false, FarIntensity = 0.1, FocusDistance = 0.05, InFocusRadius = 30, NearIntensity = 0.75 } },
		{ "BlurEffect", "PackOpeningBlur", { Enabled = true, Size = 0 } },
		{ "BlurEffect", "PurchasePromptBlur", { Enabled = false, Size = 0 } },
		{ "SunRaysEffect", "SunRays", { Enabled = true, Intensity = 0.01, Spread = 1 } },
		{ "SunRaysEffect", "SunRays", { Enabled = true, Intensity = 0.01, Spread = 0.1 } },
		{ "ColorCorrectionEffect", "TackleMapColor", { Enabled = true, Brightness = 0, Contrast = 0.03, Saturation = 0.04, TintColor = rgb(255, 255, 255) }, nil, { TackleMapPolish = true } },
		{ "ColorCorrectionEffect", "VFX", { Enabled = true, Brightness = 0, Contrast = 0, Saturation = 0, TintColor = rgb(255, 255, 255) } },
	} },
	{ "Atmosphere", "Atmosphere", { Density = 0.16, Offset = 0, Color = rgb(220, 242, 255), Decay = rgb(118, 146, 170), Glare = 0.16, Haze = 0.22 } },
	{ "Sky", "s", {
		CelestialBodiesShown = true, MoonAngularSize = 11, MoonTextureId = "rbxasset://sky/moon.jpg",
		SkyboxBk = "rbxassetid://16573631102", SkyboxDn = "rbxassetid://16573631950", SkyboxFt = "rbxassetid://16573632795",
		SkyboxLf = "rbxassetid://16573633258", SkyboxRt = "rbxassetid://16573633908", SkyboxUp = "rbxassetid://16573634370",
		SkyboxOrientation = Vector3.zero, StarCount = 3000, SunAngularSize = 21, SunTextureId = "rbxasset://sky/sun.jpg",
	} },
	{ "BloomEffect", "Bloom", { Enabled = true, Intensity = 0.45, Size = 24, Threshold = 1.05 } },
	{ "ColorCorrectionEffect", "ColorCorrection", { Enabled = true, Brightness = -0.1, Contrast = 0.12, Saturation = 1, TintColor = rgb(242, 250, 255) } },
	{ "DepthOfFieldEffect", "DepthOfField", { Enabled = false, FarIntensity = 0.1, FocusDistance = 0.05, InFocusRadius = 30, NearIntensity = 0.75 } },
	{ "SunRaysEffect", "SunRays", { Enabled = true, Intensity = 0.045, Spread = 0.82 } },
}

local function build(rows, parent)
	for _, row in rows do
		local inst = Instance.new(row[1])
		inst.Name = row[2]
		for prop, value in row[3] do
			inst[prop] = value
		end
		for key, value in row[5] or {} do
			inst:SetAttribute(key, value)
		end
		if row[4] then
			build(row[4], inst)
		end
		inst.Parent = parent
	end
end

-- Keep the old setup so nothing is lost if this place had lighting worth saving.
local backup = Instance.new("Folder")
backup.Name = "Lighting_Backup_" .. os.date("%Y%m%d_%H%M%S")
for prop in LIGHTING_PROPS do
	local ok, value = pcall(function()
		return Lighting[prop]
	end)
	if ok and typeof(value) ~= "EnumItem" then
		backup:SetAttribute(prop, value)
	end
end
for _, child in Lighting:GetChildren() do
	child.Parent = backup
end
backup.Parent = ServerStorage

for prop, value in LIGHTING_PROPS do
	local ok, err = pcall(function()
		Lighting[prop] = value
	end)
	if not ok then
		warn("Lighting property failed: " .. prop .. " " .. tostring(err))
	end
end
build(CHILDREN, Lighting)

return "Applied. Lighting children: " .. #Lighting:GetChildren() .. ". Backup: ServerStorage." .. backup.Name
