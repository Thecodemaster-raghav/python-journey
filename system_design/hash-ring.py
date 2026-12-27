import hashlib

# helper function for finding hashing the key; used in both function
def helper(text):
    m = str.encode(text)
    position = hashlib.sha256(m)
    rings_position = int(position.hexdigest(), 16) % RING_SIZE
    return rings_position

# taking a add_shard(name) function that hashes a name to get a position 
RING_SIZE = 360
ring = {}
def add_shard(name):
    shard_position = helper(name)
    ring[shard_position] = name
    return ring

# get_shard function to access the shards using keys from add_shard
def get_shard(key):
    if not ring:
        raise ValueError("no shards")
    else:
        sorted_ring = sorted(ring)
    shard_keys = helper(key)
    for position in sorted_ring:
        if position >= shard_keys:
            return ring[position]
    return ring[sorted_ring[0]]

def main():
    add_shard("s1")
    add_shard("s2")
    add_shard("s3")
    add_shard("s4")
    before = {}
    for number in range(1000):
        key_string = f"user_{number}"
        shard = get_shard(key_string)
        before[key_string]=shard
    add_shard("s5")
    moved_shards = 0
    bad_shard = 0
    for each_num in range(1000):
        new_key = f"user_{each_num}"
        new_shard = get_shard(new_key)
        old_shard = before[new_key]
        moved = old_shard != new_shard
        if moved and new_shard != "s5": # a correctness check; did any key move to the WRONG place? 
            bad_shard += 1
        if old_shard != new_shard: # counting which keys did not matched and moved
            moved_shards += 1
    print(bad_shard)
    print(moved_shards)
    print(moved_shards/1000*100)
    print(sorted(ring))

if __name__ == "__main__":
    main()