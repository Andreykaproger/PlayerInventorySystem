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

local function delete_items_from_inventory(ARGV)
    local owner = ARGV[1]
    local item_id = tonumber(ARGV[2])

    local value = exist_item_and_player(item_id, owner)

    if value > 0 then
        return value
    end

    redis.call("SREM", "inventory" .. ":" .. owner, item_id)
    redis.call("DEL", "item" .. ":" .. item_id)

    return 0
end

return delete_items_from_inventory(ARGV)