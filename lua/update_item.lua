local function exist_item_and_player(item_id, player)

    local exist = redis.call("EXISTS", "inventory" .. ":" .. player)
    local exist_item = redis.call("HEXISTS", "item" .. ":" .. item_id, "name")

    if exist == 0 then
        return 1
    end

    if exist_item == 0 then
        return 2
    end

    return 0
end

local function update_item_property(KEYS,ARGV)
    local property_name = KEYS[1]
    local property = ARGV[1]
    local item_id = tonumber(ARGV[2])
    local owner = ARGV[3]

    local property_exist = redis.call("HEXISTS", "item" .. ":" .. item_id, property_name)

    local value = exist_item_and_player(item_id, owner)

    if value > 0 then
        return value
    end

    if property_exist == 0 then
        return 3
    end

    if property_name ~= "rarity" and property_name ~= "name" then
        return 4
    end

    redis.call("HSET", "item" .. ":" .. item_id, property_name, property)

    return 0
end

return update_item_property(KEYS, ARGV)