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

return trade_offer_players(ARGV)