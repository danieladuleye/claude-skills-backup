-- Two-Round Automated Critic Gate for Roblox Place Overhauls
-- Run via Roblox_Studio.execute_luau (datamodel_type = "Edit") in Round 1 and again in Round 2 after fixes.
-- Edit BANNED_BRAND_TERMS and BANNED_MONETIZATION_IDS before running.

local BANNED_BRAND_TERMS = {
	-- Example: "OldTemplateName", "SellerStudioName"
}

local BANNED_MONETIZATION_IDS = {
	-- Example: "123456789" (old seller GamePass / DevProduct IDs that must be zero)
}

local SCAN_ROOTS = {
	workspace,
	game.ReplicatedStorage,
	game.ServerScriptService,
	game.ServerStorage,
	game.StarterGui,
	game.StarterPlayer,
	game.StarterPack,
}

local function isArchived(inst)
	if not inst:IsDescendantOf(game.ServerStorage) then
		return false
	end
	local p = inst:GetFullName()
	return string.find(p, "ArchivedAssets", 1, true) ~= nil
		or string.find(p, "OverhaulBackup", 1, true) ~= nil
end

local defects = {}
local compiledOk = 0
local compileFails = 0

local function checkAttributes(inst)
	for attrName, attrVal in pairs(inst:GetAttributes()) do
		local valStr = tostring(attrVal)
		local lowerVal = string.lower(valStr)
		for _, term in ipairs(BANNED_BRAND_TERMS) do
			if term ~= "" and string.find(lowerVal, string.lower(term), 1, true) then
				table.insert(defects, "[BRAND_IN_ATTR] '" .. term .. "' on " .. inst:GetFullName() .. "." .. attrName)
			end
		end
		for _, badId in ipairs(BANNED_MONETIZATION_IDS) do
			if badId ~= "" and string.find(valStr, badId, 1, true) then
				table.insert(defects, "[OLD_MONETIZATION_ATTR] " .. badId .. " on " .. inst:GetFullName() .. "." .. attrName)
			end
		end
	end
end

-- 1. Compile check 100% of live scripts + banned brand/monetization/backdoor scan
for _, root in ipairs(SCAN_ROOTS) do
	if root then
		for _, inst in ipairs(root:GetDescendants()) do
			if isArchived(inst) then
				continue
			end
			checkAttributes(inst)

			if inst:IsA("LuaSourceContainer") then
				local src = inst.Source or ""
				local fn, err = loadstring(src, inst:GetFullName())
				if fn then
					compiledOk += 1
				else
					compileFails += 1
					table.insert(defects, "[COMPILE] " .. inst:GetFullName() .. " => " .. tostring(err))
				end

				for num in string.gmatch(src, "require%s*%(%s*(%d+)%s*%)") do
					table.insert(defects, "[BACKDOOR?] require(" .. num .. ") in " .. inst:GetFullName())
				end

				local lowerSrc = string.lower(src)
				for _, term in ipairs(BANNED_BRAND_TERMS) do
					if term ~= "" and string.find(lowerSrc, string.lower(term), 1, true) then
						table.insert(defects, "[BRAND_IN_SCRIPT] '" .. term .. "' in " .. inst:GetFullName())
					end
				end
				for _, badId in ipairs(BANNED_MONETIZATION_IDS) do
					if badId ~= "" and string.find(src, badId, 1, true) then
						table.insert(defects, "[OLD_MONETIZATION_ID] " .. badId .. " in " .. inst:GetFullName())
					end
				end
			elseif inst:IsA("TextLabel") or inst:IsA("TextButton") or inst:IsA("TextBox") then
				local txt = inst.Text or ""
				local lowerTxt = string.lower(txt)
				for _, term in ipairs(BANNED_BRAND_TERMS) do
					if term ~= "" and string.find(lowerTxt, string.lower(term), 1, true) then
						table.insert(defects, "[BRAND_IN_UI] '" .. term .. "' in " .. inst:GetFullName())
					end
				end
				if inst:IsDescendantOf(game.StarterGui) and txt ~= "" and not inst.TextScaled then
					table.insert(defects, "[UI_NOT_TEXTSCALED] " .. inst:GetFullName())
				end
			elseif inst:IsA("StringValue") then
				local lowerVal = string.lower(inst.Value or "")
				for _, term in ipairs(BANNED_BRAND_TERMS) do
					if term ~= "" and string.find(lowerVal, string.lower(term), 1, true) then
						table.insert(defects, "[BRAND_IN_VALUE] '" .. term .. "' in " .. inst:GetFullName())
					end
				end
			end
		end
	end
end

-- 2. StarterGui hygiene: flag modals left Visible=true in Edit mode + large raw Offset frames
for _, sg in ipairs(game.StarterGui:GetChildren()) do
	if sg:IsA("ScreenGui") then
		local modals = sg:FindFirstChild("Modals") or sg:FindFirstChild("Menus")
		if modals then
			for _, m in ipairs(modals:GetChildren()) do
				if m:IsA("GuiObject") and m.Visible then
					table.insert(defects, "[MODAL_LEFT_VISIBLE] " .. m:GetFullName())
				end
			end
		end
		for _, d in ipairs(sg:GetDescendants()) do
			if d:IsA("Frame") and (d.Size.X.Offset > 250 or d.Size.Y.Offset > 250) and d.Size.X.Scale == 0 and d.Size.Y.Scale == 0 then
				table.insert(defects, "[UI_FIXED_OFFSET_RISK] " .. d:GetFullName() .. " size=" .. tostring(d.Size))
			end
		end
	end
end

-- 3. Onboarding / Spawn check
local spawns = {}
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("SpawnLocation") then
		table.insert(spawns, d)
	end
end
if #spawns == 0 then
	table.insert(defects, "[SPAWN_MISSING] No SpawnLocation found in Workspace")
end

-- 4. MeshPart CollisionFidelity sanity check on large visual shells (flag Box on doorway-sized models)
local largeBoxMeshes = 0
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("MeshPart") and d.CanCollide and d.CollisionFidelity == Enum.CollisionFidelity.Box then
		if d.Size.X > 12 and d.Size.Y > 8 and d.Size.Z > 12 then
			largeBoxMeshes += 1
		end
	end
end
if largeBoxMeshes > 0 then
	table.insert(defects, "[COLLISION_WARNING] " .. largeBoxMeshes .. " large collidable MeshPart(s) use Box CollisionFidelity (verify doorways are not blocked)")
end

local status = (#defects == 0) and "PASS" or "FAIL"
local out = {
	string.format("CRITIC_STATUS=%s | COMPILED_OK=%d | COMPILE_FAILS=%d | SPAWNS=%d | DEFECTS=%d",
		status, compiledOk, compileFails, #spawns, #defects),
}
if #defects > 0 then
	local limit = math.min(#defects, 60)
	for i = 1, limit do
		table.insert(out, "  " .. defects[i])
	end
	if #defects > limit then
		table.insert(out, string.format("  ... and %d more defects", #defects - limit))
	end
end
return table.concat(out, "\n")
