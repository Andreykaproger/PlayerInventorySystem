local function check_player_inventory(ARGV)
    local owner = ARGV[1]

    local player_exist = redis.call("EXISTS", "inventory" .. ":" .. owner)

    if player_exist == 0 then
        return 1
    end

    local items = redis.call("SMEMBERS", "inventory" .. ":" .. owner)

    local result = {}
    for i, item_key in ipairs(items) do
        local item_info = redis.call("HMGET", "item" .. ":" .. item_key, "name", "rarity")
        table.insert(result, item_info)
    end

    return result

end

return check_player_inventory(ARGV)