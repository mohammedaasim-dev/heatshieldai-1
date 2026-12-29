import time


# =========================================================
# IN-MEMORY CACHE
# =========================================================

_cache = {}


# =========================================================
# GET
# =========================================================

def get_cache(key):
    """
    Return cached value if it exists and has not expired.
    """

    item = _cache.get(key)

    if item is None:
        return None

    value, expiry = item

    # Expired
    if time.time() >= expiry:
        del _cache[key]
        return None

    return value


# =========================================================
# SET
# =========================================================

def set_cache(
    key,
    value,
    ttl_seconds
):
    """
    Store value in cache for the specified TTL.
    """

    expiry = (
        time.time()
        + ttl_seconds
    )

    _cache[key] = (
        value,
        expiry
    )


# =========================================================
# DELETE
# =========================================================

def delete_cache(key):
    """
    Remove a specific cache entry.
    """

    if key in _cache:
        del _cache[key]


# =========================================================
# CLEAR
# =========================================================

def clear_cache():
    """
    Remove all cached values.
    """

    _cache.clear()


# =========================================================
# CACHE INFO
# =========================================================

def cache_size():
    """
    Return number of cached entries.
    """

    return len(_cache)