local function add_item_to_inventory(ARGV)
    local item_name = ARGV[1]
    local owner = ARGV[2]
    local item_id = tonumber(ARGV[3])
    local rarity = ARGV[4]
    local created_at = ARGV[5]

    if not item_id then
        return 1
    end

    local item_id_exist = redis.call("HEXISTS", "item" .. ":" .. item_id, "name")

    if item_id_exist == 1 then
        return 2
    end

    redis.call("HSET", "item" .. ":" .. item_id, "name" , item_name, "rarity", rarity, "created_at", created_at, "owner", owner)
    redis.call("SADD", "inventory" .. ":" .. owner, item_id)

    return 0
end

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

local function trade_offer_players(ARGV)
    local item_id_1 = ARGV[1]
    local item_id_2 = ARGV[2]
    local owner_1 = ARGV[3]
    local owner_2 = ARGV[4]

    local value_1 = exist_item_and_player(item_id_1, owner_1)
    local value_2 = exist_item_and_player(item_id_2, owner_2)

    if value_1 > 0 then
        return value_1
    end

    if value_2 > 0 then
        return value_2 + 2
    end

    local owner_1_own_item_1 = redis.call("SISMEMBER", "inventory" .. ":" .. owner_1, item_id_1)
    local owner_2_own_item_2 = redis.call("SISMEMBER", "inventory" .. ":" .. owner_2, item_id_2)

    if owner_1_own_item_1 == 0 then
        return 5
    end

    if owner_2_own_item_2 == 0 then
        return 6
    end

    redis.call("SREM", "inventory" .. ":" .. owner_1, item_id_1)
    redis.call("SREM", "inventory" .. ":" .. owner_2, item_id_2)
    redis.call("HSET", "item" .. ":" .. item_id_1, "owner", owner_2)
    redis.call("HSET", "item" .. ":" .. item_id_2, "owner", owner_1)
    redis.call("SADD", "inventory" .. ":" .. owner_1, item_id_2)
    redis.call("SADD", "inventory" .. ":" .. owner_2, item_id_1)

    return 0
end