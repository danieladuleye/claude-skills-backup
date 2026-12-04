-- Read-only Roblox Studio audit for the first selected Instance, or Workspace.
-- Run in Edit mode through the command bar or Studio execution tooling.

local Selection = game:GetService("Selection")
local HttpService = game:GetService("HttpService")

local selected = Selection:Get()
local root: Instance = selected[1] or workspace

local counts: {[string]: number} = {}
local materials: {[string]: number} = {}
local materialVariants: {[string]: number} = {}
local meshIds: {[string]: {string}} = {}
local textureIds: {[string]: {string}} = {}
local issues = {
	unanchored = {},
	semiTransparent = {},
	preciseCollision = {},
	preciseRender = {},
	scripts = {},
	constraints = {},
	emptyMeshId = {},
}

local boundsMin = Vector3.new(math.huge, math.huge, math.huge)
local boundsMax = Vector3.new(-math.huge, -math.huge, -math.huge)
local basePartCount = 0
local collidableCount = 0
local touchableCount = 0
local queryableCount = 0
local shadowCount = 0

local function addIssue(bucket: {string}, instance: Instance)
	if #bucket < 50 then
		table.insert(bucket, instance:GetFullName())
	end
end

local function addAssetUse(bucket: {[string]: {string}}, assetId: string, instance: Instance)
	if assetId == "" then
		return
	end
	local uses = bucket[assetId]
	if not uses then
		uses = {}
		bucket[assetId] = uses
	end
	if #uses < 20 then
		table.insert(uses, instance:GetFullName())
	end
end

local function includePartBounds(part: BasePart)
	for x = -1, 1, 2 do
		for y = -1, 1, 2 do
			for z = -1, 1, 2 do
				local corner = part.CFrame:PointToWorldSpace(
					Vector3.new(
						part.Size.X * 0.5 * x,
						part.Size.Y * 0.5 * y,
						part.Size.Z * 0.5 * z
					)
				)
				boundsMin = Vector3.new(
					math.min(boundsMin.X, corner.X),
					math.min(boundsMin.Y, corner.Y),
					math.min(boundsMin.Z, corner.Z)
				)
				boundsMax = Vector3.new(
					math.max(boundsMax.X, corner.X),
					math.max(boundsMax.Y, corner.Y),
					math.max(boundsMax.Z, corner.Z)
				)
			end
		end
	end
end

local descendants = root:GetDescendants()
table.insert(descendants, root)

for _, instance in descendants do
	counts[instance.ClassName] = (counts[instance.ClassName] or 0) + 1

	if instance:IsA("BasePart") then
		basePartCount += 1
		includePartBounds(instance)

		materials[instance.Material.Name] = (materials[instance.Material.Name] or 0) + 1
		if instance.MaterialVariant ~= "" then
			materialVariants[instance.MaterialVariant] =
				(materialVariants[instance.MaterialVariant] or 0) + 1
		end

		if not instance.Anchored then
			addIssue(issues.unanchored, instance)
		end
		if instance.Transparency > 0 and instance.Transparency < 1 then
			addIssue(issues.semiTransparent, instance)
		end
		if instance.CanCollide then
			collidableCount += 1
		end
		if instance.CanTouch then
			touchableCount += 1
		end
		if instance.CanQuery then
			queryableCount += 1
		end
		if instance.CastShadow then
			shadowCount += 1
		end
	end

	if instance:IsA("MeshPart") then
		local ok, meshId = pcall(function()
			return instance.MeshId
		end)
		if ok then
			if meshId == "" then
				addIssue(issues.emptyMeshId, instance)
			else
				addAssetUse(meshIds, meshId, instance)
			end
		end
		if instance.CollisionFidelity == Enum.CollisionFidelity.PreciseConvexDecomposition then
			addIssue(issues.preciseCollision, instance)
		end
		if instance.RenderFidelity == Enum.RenderFidelity.Precise then
			addIssue(issues.preciseRender, instance)
		end
	elseif instance:IsA("UnionOperation") then
		if instance.CollisionFidelity == Enum.CollisionFidelity.PreciseConvexDecomposition then
			addIssue(issues.preciseCollision, instance)
		end
		if instance.RenderFidelity == Enum.RenderFidelity.Precise then
			addIssue(issues.preciseRender, instance)
		end
	end

	if instance:IsA("Decal") or instance:IsA("Texture") then
		addAssetUse(textureIds, instance.Texture, instance)
	elseif instance:IsA("SurfaceAppearance") then
		local surfaceMaps = {
			instance.ColorMap,
			instance.MetalnessMap,
			instance.NormalMap,
			instance.RoughnessMap,
		}
		local hasEmissive, emissiveMask = pcall(function()
			return instance.EmissiveMaskContent
		end)
		if hasEmissive and emissiveMask ~= nil then
			table.insert(surfaceMaps, tostring(emissiveMask))
		end
		for _, value in surfaceMaps do
			addAssetUse(textureIds, value, instance)
		end
	end

	if instance:IsA("LuaSourceContainer") then
		addIssue(issues.scripts, instance)
	elseif instance:IsA("Constraint") or instance:IsA("JointInstance") then
		addIssue(issues.constraints, instance)
	end
end

local function duplicateAssetGroups(bucket: {[string]: {string}}): number
	local duplicateGroups = 0
	for _, uses in bucket do
		if #uses > 1 then
			duplicateGroups += 1
		end
	end
	return duplicateGroups
end

local bounds = nil
if basePartCount > 0 then
	bounds = {
		min = {boundsMin.X, boundsMin.Y, boundsMin.Z},
		max = {boundsMax.X, boundsMax.Y, boundsMax.Z},
		size = {
			boundsMax.X - boundsMin.X,
			boundsMax.Y - boundsMin.Y,
			boundsMax.Z - boundsMin.Z,
		},
		center = {
			(boundsMin.X + boundsMax.X) * 0.5,
			(boundsMin.Y + boundsMax.Y) * 0.5,
			(boundsMin.Z + boundsMax.Z) * 0.5,
		},
	}
end

local report = {
	root = root:GetFullName(),
	className = root.ClassName,
	summary = {
		descendants = #descendants - 1,
		baseParts = basePartCount,
		collidable = collidableCount,
		touchable = touchableCount,
		queryable = queryableCount,
		castShadow = shadowCount,
		uniqueMeshIds = (function()
			local count = 0
			for _ in meshIds do
				count += 1
			end
			return count
		end)(),
		reusedMeshIdGroups = duplicateAssetGroups(meshIds),
		uniqueTextureIds = (function()
			local count = 0
			for _ in textureIds do
				count += 1
			end
			return count
		end)(),
		reusedTextureIdGroups = duplicateAssetGroups(textureIds),
	},
	bounds = bounds,
	classCounts = counts,
	materials = materials,
	materialVariants = materialVariants,
	meshIds = meshIds,
	textureIds = textureIds,
	issues = issues,
	notes = {
		"Review issue lists in context; precise collision, scripts, transparency, and shadows may be intentional.",
		"Triangle and draw-call counts require Studio render/performance tools; they are not exposed by this hierarchy audit.",
		"Issue lists are capped at 50 paths and asset-use lists at 20 paths.",
	},
}

print("ROBLOX_BUILD_AUDIT=" .. HttpService:JSONEncode(report))
return report
