-- Full Read-Only Roblox Place Inventory, Backdoor & Foreign Asset Ownership Audit
-- Run via Roblox_Studio.execute_luau (datamodel_type = "Edit").
-- Configure MAX_OWNER_LOOKUPS if you want to check more/fewer unique asset IDs via MarketplaceService.

local MarketplaceService = game:GetService("MarketplaceService")

local MAX_OWNER_LOOKUPS = 45
local OWNED_CREATOR_IDS = {
	[game.CreatorId] = true,
	-- Add extra owned UserId/GroupId keys here if assets live under both your user and group
}

local ROBLOX_BUILT_IN_CREATORS = {
	[1] = true, -- Roblox official account
}

local SCAN_ROOTS = {
	workspace,
	game.ReplicatedStorage,
	game.ServerScriptService,
	game.ServerStorage,
	game.StarterGui,
	game.StarterPlayer,
	game.StarterPack,
	game.Lighting,
	game.SoundService,
}

local ASSET_PROPS = {
	{ class = "MeshPart", props = { "MeshId", "TextureID" }, kind = "Mesh" },
	{ class = "SpecialMesh", props = { "MeshId", "TextureId" }, kind = "Mesh" },
	{ class = "SurfaceAppearance", props = { "ColorMap", "MetalnessMap", "NormalMap", "RoughnessMap" }, kind = "Texture" },
	{ class = "Decal", props = { "Texture" }, kind = "Image" },
	{ class = "Texture", props = { "Texture" }, kind = "Image" },
	{ class = "ImageLabel", props = { "Image" }, kind = "Image" },
	{ class = "ImageButton", props = { "Image", "HoverImage", "PressedImage" }, kind = "Image" },
	{ class = "Sound", props = { "SoundId" }, kind = "Audio" },
	{ class = "AudioPlayer", props = { "Asset" }, kind = "Audio" },
	{ class = "Animation", props = { "AnimationId" }, kind = "Animation" },
	{ class = "ParticleEmitter", props = { "Texture" }, kind = "VFX" },
	{ class = "Beam", props = { "Texture" }, kind = "VFX" },
	{ class = "Trail", props = { "Texture" }, kind = "VFX" },
	{ class = "Shirt", props = { "ShirtTemplate" }, kind = "Clothing" },
	{ class = "Pants", props = { "PantsTemplate" }, kind = "Clothing" },
	{ class = "ShirtGraphic", props = { "Graphic" }, kind = "Clothing" },
	{ class = "Sky", props = { "SkyboxBk", "SkyboxDn", "SkyboxFt", "SkyboxLf", "SkyboxRt", "SkyboxUp", "MoonTextureId", "SunTextureId" }, kind = "Skybox" },
}

local function extractId(str)
	if type(str) ~= "string" or str == "" then
		return nil
	end
	if string.find(str, "rbxasset://", 1, true) then
		return nil -- Engine built-in asset, always safe
	end
	local id = string.match(str, "rbxassetid://(%d+)")
		or string.match(str, "[?&]id=(%d+)")
		or string.match(str, "^(%d+)$")
	return id and tonumber(id) or nil
end

local assets = {} -- [assetId] = { kind, count, sample, priority }
local function recordAsset(id, kind, samplePath, priority)
	if not id or id <= 0 then
		return
	end
	local entry = assets[id]
	if not entry then
		assets[id] = { kind = kind, count = 1, sample = samplePath, priority = priority }
	else
		entry.count += 1
		if priority < entry.priority then
			entry.priority = priority
			entry.kind = kind
		end
	end
end

local counts = {
	scripts = 0,
	serverScripts = 0,
	localScripts = 0,
	modules = 0,
	remotes = 0,
	screenGuis = 0,
}

local securityFlags = {}
local monetizationHits = {}
local datastoreHits = {}

local function scanScript(scr)
	counts.scripts += 1
	if scr:IsA("LocalScript") then
		counts.localScripts += 1
	elseif scr:IsA("ModuleScript") then
		counts.modules += 1
	else
		counts.serverScripts += 1
	end

	local src = scr.Source or ""
	local path = scr:GetFullName()

	-- Security / backdoor & hardcoded admin check
	for num in string.gmatch(src, "require%s*%(%s*(%d+)%s*%)") do
		table.insert(securityFlags, "REQUIRE_ID(" .. num .. ") in " .. path)
	end
	for _, pat in ipairs({ "getfenv", "setfenv", "loadstring" }) do
		if string.find(src, pat, 1, true) then
			table.insert(securityFlags, string.upper(pat) .. " in " .. path)
		end
	end
	if string.find(src, "UserId%s*==%s*%d%d%d%d%d+") then
		table.insert(securityFlags, "HARDCODED_USERID_CHECK in " .. path)
	end

	-- Monetization / DataStore tracking
	if string.find(src, "MarketplaceService", 1, true)
		or string.find(src, "GamePass", 1, true)
		or string.find(src, "ProcessReceipt", 1, true)
		or string.find(src, "PromptProductPurchase", 1, true)
	then
		table.insert(monetizationHits, path)
	end
	if string.find(src, "DataStoreService", 1, true) then
		table.insert(datastoreHits, path)
	end

	-- Script-embedded rbxassetid literals
	for idStr in string.gmatch(src, "rbxassetid://(%d+)") do
		recordAsset(tonumber(idStr), "ScriptLiteral", path, 3)
	end
	for idStr in string.gmatch(src, "roblox%.com/asset/%?id=(%d+)") do
		recordAsset(tonumber(idStr), "ScriptLiteral", path, 3)
	end
end

for _, root in ipairs(SCAN_ROOTS) do
	if root then
		for _, inst in ipairs(root:GetDescendants()) do
			-- Skip backup/archive folders so audit reflects LIVE place only
			if inst:IsDescendantOf(game.ServerStorage)
				and (string.find(inst:GetFullName(), "ArchivedAssets", 1, true)
					or string.find(inst:GetFullName(), "OverhaulBackup", 1, true))
			then
				continue
			end

			if inst:IsA("LuaSourceContainer") then
				scanScript(inst)
			elseif inst:IsA("RemoteEvent") or inst:IsA("RemoteFunction") or inst:IsA("UnreliableRemoteEvent") then
				counts.remotes += 1
			elseif inst:IsA("ScreenGui") then
				counts.screenGuis += 1
			end

			for _, spec in ipairs(ASSET_PROPS) do
				if inst:IsA(spec.class) then
					-- Priority 1: Animations & Audio (fail silently if unowned!); Priority 2: Meshes/UI/VFX
					local prio = (spec.kind == "Animation" or spec.kind == "Audio") and 1 or 2
					for _, prop in ipairs(spec.props) do
						local ok, val = pcall(function()
							return inst[prop]
						end)
						if ok and val then
							local id = extractId(tostring(val))
							if id then
								recordAsset(id, spec.kind, inst:GetFullName() .. "." .. prop, prio)
							end
						end
					end
				end
			end
		end
	end
end

-- Check ServerScriptService presence (sanity signal for ownership gate)
local sssScripts = 0
for _, d in ipairs(game.ServerScriptService:GetDescendants()) do
	if d:IsA("LuaSourceContainer") then
		sssScripts += 1
	end
end

-- Sort unique assets by priority (Animations/Audio first, then highest usage count)
local sortedIds = {}
for id, info in pairs(assets) do
	table.insert(sortedIds, { id = id, info = info })
end
table.sort(sortedIds, function(a, b)
	if a.info.priority ~= b.info.priority then
		return a.info.priority < b.info.priority
	end
	return a.info.count > b.info.count
end)

local ownedCount, builtInCount, foreignList, uncheckedCount = 0, 0, {}, 0
for idx, item in ipairs(sortedIds) do
	if idx <= MAX_OWNER_LOOKUPS then
		local ok, prod = pcall(function()
			return MarketplaceService:GetProductInfo(item.id)
		end)
		if ok and type(prod) == "table" and type(prod.Creator) == "table" then
			local cid = prod.Creator.CreatorTargetId or prod.Creator.Id or 0
			local cname = tostring(prod.Creator.Name or "Unknown")
			if OWNED_CREATOR_IDS[cid] then
				ownedCount += 1
			elseif ROBLOX_BUILT_IN_CREATORS[cid] then
				builtInCount += 1
			else
				table.insert(foreignList, string.format(
					"[%s] id=%d owner=%s(%d) uses=%d sample=%s",
					item.info.kind, item.id, cname, cid, item.info.count, item.info.sample
				))
			end
		else
			table.insert(foreignList, string.format(
				"[%s] id=%d owner=LOOKUP_FAILED uses=%d sample=%s",
				item.info.kind, item.id, item.info.count, item.info.sample
			))
		end
	else
		uncheckedCount += 1
	end
end

local out = {
	string.format("PLACE: CreatorId=%d | PlaceId=%d | GameId=%d", game.CreatorId, game.PlaceId, game.GameId),
	string.format("INVENTORY: Scripts=%d (Server=%d, Local=%d, Module=%d, InSSS=%d) | Remotes=%d | ScreenGuis=%d",
		counts.scripts, counts.serverScripts, counts.localScripts, counts.modules, sssScripts, counts.remotes, counts.screenGuis),
	string.format("OWNERSHIP_SIGNAL: %s", (sssScripts == 0 and counts.localScripts > 0) and "WARNING_EMPTY_SSS_WITH_LOCALSCRIPTS" or "OK"),
	string.format("SECURITY_FLAGS(%d): %s", #securityFlags, #securityFlags > 0 and ("\n  " .. table.concat(securityFlags, "\n  ")) or "NONE"),
	string.format("MONETIZATION_SCRIPTS(%d): %s", #monetizationHits, #monetizationHits > 0 and table.concat(monetizationHits, ", ") or "NONE"),
	string.format("DATASTORE_SCRIPTS(%d): %s", #datastoreHits, #datastoreHits > 0 and table.concat(datastoreHits, ", ") or "NONE"),
	string.format("ASSETS: unique=%d | owned=%d | robloxBuiltIn=%d | foreignOrFailed=%d | uncheckedOverCap=%d",
		#sortedIds, ownedCount, builtInCount, #foreignList, uncheckedCount),
}
if #foreignList > 0 then
	table.insert(out, "FOREIGN_ASSETS:\n  " .. table.concat(foreignList, "\n  "))
end

return table.concat(out, "\n")
