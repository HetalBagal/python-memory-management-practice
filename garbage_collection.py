import gc

# Enable garbage collector
gc.enable()

# Run garbage collection
gc.collect()

# Show garbage collection stats
print(gc.get_stats())

# Unreachable objects
print(gc.garbage)