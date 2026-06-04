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

return add_item_to_inventory(ARGV)