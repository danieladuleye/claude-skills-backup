--!strict
----------------------------------------------------------------
-- Game config — all tuning numbers live here as typed data.
----------------------------------------------------------------
export type GameConfig = {
	Example: {
		-- Minimum seconds between two hello requests from one player.
		helloCooldown: number,
	},
}

local GameConfig: GameConfig = {
	Example = {
		helloCooldown = 1,
	},
}

return table.freeze(GameConfig)
