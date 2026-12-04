--!strict
-- Read-only geometric QA probe for a Roblox structure.
--
-- Complements audit_studio_build.luau: that one checks properties and hierarchy,
-- this one fires rays at the geometry to find holes a property audit cannot see.
--
-- Run in Edit mode via the command bar or execute_luau with the target Model
-- selected, or set TARGET_NAME.
--
-- WHAT IT TESTS
--
--   Shell coverage. A column is "enclosed" when horizontal rays from it hit shell
--   geometry in +X, -X, +Z and -Z. Every enclosed column must have something above
--   it (a roof) and something below it (a floor). Enclosed columns that are open
--   top-to-bottom are holes.
--
--   Headroom. An avatar-sized box swept along supplied routes.
--
--   Static defects. Grid residues, stud policy, anchoring, collision share,
--   duplicate transforms, degenerate sizes.
--
-- SCOPE MATTERS. Point SHELL_HINTS at the architecture only. Landscape folders
-- produce false positives: a fountain rim or a walled planter encloses columns
-- that legitimately have no roof. This was observed on a real accepted build,
-- where seven "holes" all turned out to be the inside of a garden basin.
--
-- FLOOR_DATUMS must list the Y height of each storey's walking surface, a couple
-- of studs above the slab. Guessing from the bounding box does not work, because
-- the box includes grounds and roofs.
--
-- Nothing is mutated. Safe to run at any time.

local TARGET_NAME: string? = nil -- nil = use current selection

-- Child names to treat as the architectural shell. Substring match, lowercased.
local SHELL_HINTS: { string } = {
	"shell", "foundation", "wall", "roof", "floor", "porch", "opening", "exterior", "structure",
}

-- Y heights of each storey's walking surface. Leave empty to auto-scan the shell
-- height range, which is noisier but needs no setup.
local FLOOR_DATUMS: { number } = {}

-- Optional routes to sweep for headroom: each entry is a pair of world positions.
local ROUTES: { { Vector3 } } = {}

local GRID: number = 1 -- probe spacing in studs
local AVATAR_HEIGHT: number = 5
local AVATAR_WIDTH: number = 2

--------------------------------------------------------------------------------

local Selection = game:GetService("Selection")

local function resolveTarget(): Model?
	if TARGET_NAME then
		local found = workspace:FindFirstChild(TARGET_NAME, true)
		return (found and found:IsA("Model")) and found or nil
	end
	for _, inst in ipairs(Selection:Get()) do
		if inst:IsA("Model") then return inst end
	end
	return nil
end

local target = resolveTarget()
if not target then
	warn("[probe] Select the target Model, or set TARGET_NAME.")
	return
end

local allParts: { BasePart } = {}
for _, d in ipairs(target:GetDescendants()) do
	if d:IsA("BasePart") then table.insert(allParts, d) end
end
if #allParts == 0 then
	warn("[probe] Target contains no BaseParts.")
	return
end

-- Resolve the shell subset.
local shellRoots: { Instance } = {}
for _, c in ipairs(target:GetChildren()) do
	local lower = c.Name:lower()
	for _, hint in ipairs(SHELL_HINTS) do
		if lower:find(hint, 1, true) then
			table.insert(shellRoots, c)
			break
		end
	end
end
if #shellRoots == 0 then shellRoots = { target } end

local shellParts: { BasePart } = {}
local mn, mx = Vector3.new(1e9, 1e9, 1e9), Vector3.new(-1e9, -1e9, -1e9)
for _, root in ipairs(shellRoots) do
	for _, d in ipairs(root:GetDescendants()) do
		if d:IsA("BasePart") then
			table.insert(shellParts, d)
			local h = d.Size / 2
			mn = mn:Min(d.Position - h)
			mx = mx:Max(d.Position + h)
		end
	end
end
if #shellParts == 0 then
	warn("[probe] No shell parts matched SHELL_HINTS.")
	return
end

local params = RaycastParams.new()
params.FilterType = Enum.RaycastFilterType.Include
params.FilterDescendantsInstances = shellRoots
params.IgnoreWater = true

local span = mx - mn
local reach = math.max(span.X, span.Z) + 20

local report: { string } = {}
local function line(s: string) table.insert(report, s) end

local rootNames = {}
for _, r in ipairs(shellRoots) do table.insert(rootNames, r.Name) end

line(("[probe] %s   allParts=%d   shellParts=%d"):format(target.Name, #allParts, #shellParts))
line(("  shell roots: %s"):format(table.concat(rootNames, ", ")))
line(("  shell bounds: %.1f x %.1f x %.1f   Y %.1f .. %.1f"):format(span.X, span.Y, span.Z, mn.Y, mx.Y))

--------------------------------------------------------------------------------
-- Shell coverage
--------------------------------------------------------------------------------
local datums = FLOOR_DATUMS
if #datums == 0 then
	datums = {}
	local y = mn.Y + 3
	while y < mx.Y - 2 do
		table.insert(datums, y)
		y += 4
	end
	line(("  FLOOR_DATUMS empty; auto-scanning %d heights (set them explicitly for a clean result)"):format(#datums))
end

local totalEnclosed, totalRoofMiss, totalFloorMiss = 0, 0, 0
local holes: { string } = {}

for _, probeY in ipairs(datums) do
	local enclosed, roofMiss, floorMiss = 0, 0, 0
	local x = mn.X + 0.5
	while x <= mx.X - 0.5 do
		local z = mn.Z + 0.5
		while z <= mx.Z - 0.5 do
			local o = Vector3.new(x, probeY, z)
			local isEnclosed = workspace:Raycast(o, Vector3.new(reach, 0, 0), params)
				and workspace:Raycast(o, Vector3.new(-reach, 0, 0), params)
				and workspace:Raycast(o, Vector3.new(0, 0, reach), params)
				and workspace:Raycast(o, Vector3.new(0, 0, -reach), params)
			if isEnclosed then
				enclosed += 1
				local roofed = workspace:Raycast(Vector3.new(x, mx.Y + 10, z), Vector3.new(0, -(span.Y + 20), 0), params)
				local floored = workspace:Raycast(Vector3.new(x, mn.Y - 10, z), Vector3.new(0, span.Y + 20, 0), params)
				if not roofed then
					roofMiss += 1
					if #holes < 20 then table.insert(holes, ("no roof over (%.1f, %.1f, %.1f)"):format(x, probeY, z)) end
				end
				if not floored then
					floorMiss += 1
					if #holes < 20 then table.insert(holes, ("no floor under (%.1f, %.1f, %.1f)"):format(x, probeY, z)) end
				end
			end
			z += GRID
		end
		x += GRID
	end
	totalEnclosed += enclosed
	totalRoofMiss += roofMiss
	totalFloorMiss += floorMiss
	line(("  datum Y=%-7.1f enclosedColumns=%-6d roofMisses=%-5d floorMisses=%d"):format(probeY, enclosed, roofMiss, floorMiss))
end

--------------------------------------------------------------------------------
-- Headroom along routes
--------------------------------------------------------------------------------
local overlap = OverlapParams.new()
overlap.FilterType = Enum.RaycastFilterType.Include
overlap.FilterDescendantsInstances = { target }

local headroomTests, headroomHits = 0, 0
local blockedAt: { string } = {}
local boxSize = Vector3.new(AVATAR_WIDTH, AVATAR_HEIGHT, AVATAR_WIDTH)

for _, route in ipairs(ROUTES) do
	local a, b = route[1], route[2]
	local steps = math.max(1, math.floor((b - a).Magnitude / GRID))
	for i = 0, steps do
		local pos = a:Lerp(b, i / steps) + Vector3.new(0, AVATAR_HEIGHT / 2, 0)
		headroomTests += 1
		for _, p in ipairs(workspace:GetPartBoundsInBox(CFrame.new(pos), boxSize, overlap)) do
			if p.CanCollide then
				headroomHits += 1
				if #blockedAt < 12 then
					table.insert(blockedAt, ("(%.1f, %.1f, %.1f) by %s"):format(pos.X, pos.Y, pos.Z, p:GetFullName()))
				end
				break
			end
		end
	end
end

--------------------------------------------------------------------------------
-- Static defect sweep (whole target, not just shell)
--------------------------------------------------------------------------------
local unanchored, invisibleColliders, defaultNames, nonfinite, badSize = 0, 0, 0, 0, 0
local collideCount, castShadowCount, bottomStuds, thinStuds, tilted, exactDuplicates = 0, 0, 0, 0, 0, 0
local residues: { [string]: number } = {}
local transforms: { [string]: number } = {}
local colours: { [string]: number } = {}
local materials: { [string]: number } = {}

local ref = allParts[1].Position
local FACES = { "TopSurface", "BottomSurface", "LeftSurface", "RightSurface", "FrontSurface", "BackSurface" }

for _, p in ipairs(allParts) do
	if not p.Anchored then unanchored += 1 end
	if p.CanCollide then collideCount += 1 end
	if p.CastShadow then castShadowCount += 1 end
	if p.Transparency >= 1 and p.CanCollide then invisibleColliders += 1 end
	if p.Name == "Part" or p.Name == "Model" or p.Name == "Union" then defaultNames += 1 end

	local s = p.Size
	if s.X ~= s.X or s.Y ~= s.Y or s.Z ~= s.Z then nonfinite += 1 end
	if math.min(s.X, s.Y, s.Z) <= 0.001 then badSize += 1 end

	colours[p.BrickColor.Name] = (colours[p.BrickColor.Name] or 0) + 1
	materials[p.Material.Name] = (materials[p.Material.Name] or 0) + 1

	for _, v in ipairs({ p.Position.X - ref.X, p.Position.Y - ref.Y, p.Position.Z - ref.Z }) do
		local r = v % 1
		r = math.floor(r * 20 + 0.5) / 20
		if r >= 1 then r = 0 end
		residues[tostring(r)] = (residues[tostring(r)] or 0) + 1
	end

	local key = ("%.3f,%.3f,%.3f|%.3f,%.3f,%.3f"):format(p.Position.X, p.Position.Y, p.Position.Z, s.X, s.Y, s.Z)
	transforms[key] = (transforms[key] or 0) + 1
	if transforms[key] == 2 then exactDuplicates += 1 end

	local ang = math.deg(math.acos(math.clamp(math.abs(p.CFrame.UpVector.Y), -1, 1)))
	if ang > 3 and ang < 87 then tilted += 1 end

	if p:IsA("Part") then
		if p.BottomSurface == Enum.SurfaceType.Studs then bottomStuds += 1 end
		if math.min(s.X, s.Y, s.Z) < 0.3 then
			for _, f in ipairs(FACES) do
				if (p :: any)[f] == Enum.SurfaceType.Studs then
					thinStuds += 1
					break
				end
			end
		end
	end
end

local onGrid = 0
for _, k in ipairs({ "0", "0.25", "0.5", "0.75" }) do onGrid += (residues[k] or 0) end
local gridPct = onGrid / (#allParts * 3) * 100

local function topOf(t: { [string]: number }, k: number): string
	local a = {}
	for key, v in pairs(t) do table.insert(a, { key, v }) end
	table.sort(a, function(m, n) return m[2] > n[2] end)
	local o = {}
	for i = 1, math.min(k, #a) do table.insert(o, a[i][1] .. ":" .. a[i][2]) end
	return table.concat(o, "  ")
end

local colourCount = 0
for _ in pairs(colours) do colourCount += 1 end

--------------------------------------------------------------------------------
-- Output
--------------------------------------------------------------------------------
line("")
line("COVERAGE")
line(("  enclosedColumns=%d  roofMisses=%d  floorMisses=%d"):format(totalEnclosed, totalRoofMiss, totalFloorMiss))
for _, h in ipairs(holes) do line("    " .. h) end
if #ROUTES > 0 then
	line(("  headroomTests=%d  blocked=%d"):format(headroomTests, headroomHits))
	for _, b in ipairs(blockedAt) do line("    " .. b) end
else
	line("  headroom: no ROUTES supplied")
end

line("")
line("CONSTRUCTION")
line(("  quarter-grid=%.1f%%   residues: %s"):format(gridPct, topOf(residues, 6)))
line(("  anchored=%.0f%%  canCollide=%.0f%%  castShadow=%.0f%%  tiltedParts=%d"):format(
	(#allParts - unanchored) / #allParts * 100, collideCount / #allParts * 100, castShadowCount / #allParts * 100, tilted))
line(("  materials: %s"):format(topOf(materials, 5)))
line(("  colours(%d): %s"):format(colourCount, topOf(colours, 8)))

line("")
line("DEFECTS  (target: all zero)")
line(("  unanchored=%d  exactDuplicates=%d  badSize=%d  nonfinite=%d"):format(unanchored, exactDuplicates, badSize, nonfinite))
line(("  invisibleColliders=%d  defaultNames=%d"):format(invisibleColliders, defaultNames))
line(("  bottomSurfaceStuds=%d  studsOnThinParts=%d"):format(bottomStuds, thinStuds))

line("")
line("VERDICT")
local fails: { string } = {}
if totalRoofMiss > 0 then table.insert(fails, ("%d enclosed columns have no roof"):format(totalRoofMiss)) end
if totalFloorMiss > 0 then table.insert(fails, ("%d enclosed columns have no floor"):format(totalFloorMiss)) end
if totalEnclosed == 0 then table.insert(fails, "no enclosed columns found — check SHELL_HINTS and FLOOR_DATUMS") end
if headroomHits > 0 then table.insert(fails, ("%d route samples blocked"):format(headroomHits)) end
if unanchored > 0 then table.insert(fails, ("%d unanchored parts"):format(unanchored)) end
if badSize + nonfinite > 0 then table.insert(fails, "degenerate part sizes") end
if bottomStuds > 0 then table.insert(fails, ("%d parts have BottomSurface = Studs"):format(bottomStuds)) end
if thinStuds > 0 then table.insert(fails, ("%d parts thinner than 0.3 carry studs"):format(thinStuds)) end
if exactDuplicates > 0 then table.insert(fails, ("%d exact duplicate transforms"):format(exactDuplicates)) end
if gridPct < 90 then table.insert(fails, ("only %.1f%% of coordinates sit on the quarter grid"):format(gridPct)) end
if tilted == 0 then table.insert(fails, "no tilted parts at all — is the roof a flat slab?") end
if collideCount / #allParts > 0.45 then
	table.insert(fails, ("canCollide %.0f%% — decoration is probably still colliding"):format(collideCount / #allParts * 100))
end

if #fails == 0 then
	line("  PASS")
else
	for _, f in ipairs(fails) do line("  FAIL: " .. f) end
end

local text = table.concat(report, "\n")
print(text)
return text
