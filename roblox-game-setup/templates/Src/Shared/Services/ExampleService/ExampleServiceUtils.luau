--!strict
----------------------------------------------------------------
-- Example utils — names and checks shared by server and client.
----------------------------------------------------------------
-- Rename or delete this sample service once the first real service exists.
local ExampleServiceUtils = {}

ExampleServiceUtils.NETWORK_TAG = "{{GAME_SLUG}}-example"
ExampleServiceUtils.MAX_MESSAGE_LENGTH = 64

-- Turns untrusted input into a message, or nil when it is malformed.
function ExampleServiceUtils.ParseMessage(value: unknown): string?
	if type(value) ~= "string" then
		return nil
	end
	if #value == 0 or #value > ExampleServiceUtils.MAX_MESSAGE_LENGTH then
		return nil
	end
	return value
end

return ExampleServiceUtils
